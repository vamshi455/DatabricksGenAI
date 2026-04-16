# Databricks notebook source
# MAGIC %md
# MAGIC # 02.04 — Write chunks to Delta in the shape Vector Search requires
# MAGIC
# MAGIC The exam's correct answer is the same across Q34, Q52, Q104:
# MAGIC 1. **One chunk per row** (flatten — never store arrays)
# MAGIC 2. **Unique ID per chunk** (not per doc)
# MAGIC 3. **Change Data Feed enabled** (required for Delta Sync index — Q104)
# MAGIC 4. **(Optionally) precomputed embeddings** (self-managed path)

# COMMAND ----------

from pyspark.sql import functions as F

CHUNKS_TABLE = "genai.silver.doc_chunks"

# COMMAND ----------

# MAGIC %md
# MAGIC ## Simulate upstream bronze data
# MAGIC In practice this is the output of notebook 01 (`genai.bronze.docs_raw`). We re-chunk with the header-prefix strategy from notebook 03.

# COMMAND ----------

# Pretend bronze already exists; build a tiny synthetic version so this notebook runs standalone
rows = [
    ("doc_a", "/Volumes/genai/bronze/source_docs/a.pdf", "# Policy 1\nVacation is 20 days.\n\n# Policy 2\nRemote work is allowed."),
    ("doc_b", "/Volumes/genai/bronze/source_docs/b.pdf", "# Benefits\nWe offer 401k matching up to 6%."),
]
bronze = spark.createDataFrame(rows, "doc_id STRING, source_path STRING, raw_text STRING")
bronze.createOrReplaceTempView("bronze_docs")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Chunk as a UDF and flatten to one-row-per-chunk (Q52 B ✅)

# COMMAND ----------

import re, uuid
from pyspark.sql.types import ArrayType, StringType

def header_prefix_chunk_fn(text: str):
    parts = re.split(r"(?m)^(#{1,3} .+)$", text)
    out, current = [], ""
    for p in parts:
        if not p.strip(): continue
        m = re.match(r"^(#+)\s+(.*)$", p.strip())
        if m:
            current = m.group(2)
        else:
            out.append(f"[{current}]\n{p.strip()}")
    return out

chunk_udf = F.udf(header_prefix_chunk_fn, ArrayType(StringType()))

chunked = (bronze
    .withColumn("chunks", chunk_udf("raw_text"))
    .withColumn("chunk_text", F.explode("chunks"))   # flatten — one chunk per row
    .drop("chunks","raw_text")
    .withColumn("chunk_id", F.expr("uuid()"))        # unique ID PER CHUNK, not per doc
)

display(chunked)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Write with Change Data Feed enabled (Q104 ✅)

# COMMAND ----------

(chunked.write
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .option("delta.enableChangeDataFeed", "true")
    .saveAsTable(CHUNKS_TABLE))

# Confirm CDF is enabled
print(spark.sql(f"SHOW TBLPROPERTIES {CHUNKS_TABLE}").filter("key LIKE 'delta.enableChangeDataFeed'").collect())

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why each wrong-answer distractor fails
# MAGIC
# MAGIC | Distractor | Why it's wrong |
# MAGIC |---|---|
# MAGIC | Keep one row per doc with an array of chunks | Vector Search wants one chunk per row; arrays can't be embedded as units (Q34 A, Q52 C) |
# MAGIC | Store each chunk as a JSON file in a UC Volume | Loses CDF, SQL, and Delta Sync support (Q34 D) |
# MAGIC | Use the original filename as chunk ID | Collides across chunks from the same file (Q52 C) |
# MAGIC | Precomputed embeddings without CDF | `create_delta_sync_index` fails (Q104 A) |
