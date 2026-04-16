# Databricks notebook source
# MAGIC %md
# MAGIC # 02.01 — Parse PDFs with `unstructured`
# MAGIC
# MAGIC Covers Q43: the fewest-lines-of-code parser for PDF that contains both text and tables/images.
# MAGIC
# MAGIC **Inputs**: PDFs uploaded to a Unity Catalog Volume.
# MAGIC **Output**: `genai.bronze.docs_raw` — one row per document with `doc_id`, `source_path`, `raw_text`, `elements_json`.

# COMMAND ----------

# MAGIC %pip install -q "unstructured[pdf]>=0.14.0"
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

CATALOG = "genai"
SCHEMA = "bronze"
VOLUME = "source_docs"
TABLE = f"{CATALOG}.{SCHEMA}.docs_raw"

spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG}")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{SCHEMA}")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.silver")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.gold")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {CATALOG}.{SCHEMA}.{VOLUME}")

volume_path = f"/Volumes/{CATALOG}/{SCHEMA}/{VOLUME}"
print(f"Drop your PDFs into: {volume_path}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Parse one PDF — the minimum code
# MAGIC Contrast with the exam distractors: `flask` (web framework), `numpy` (numeric), `beautifulsoup` (HTML only).

# COMMAND ----------

from unstructured.partition.pdf import partition_pdf
import json, os, hashlib

def parse_pdf(path: str) -> dict:
    elements = partition_pdf(filename=path, strategy="fast")
    full_text = "\n\n".join(str(el) for el in elements)
    return {
        "doc_id": hashlib.md5(path.encode()).hexdigest(),
        "source_path": path,
        "raw_text": full_text,
        "elements_json": json.dumps([
            {"type": el.category, "text": str(el)} for el in elements
        ]),
    }

# COMMAND ----------

# MAGIC %md
# MAGIC ## Parse every PDF in the volume and land in bronze

# COMMAND ----------

import glob
from pyspark.sql import Row

pdf_paths = glob.glob(f"{volume_path}/**/*.pdf", recursive=True)
print(f"Found {len(pdf_paths)} PDFs")

if pdf_paths:
    rows = [Row(**parse_pdf(p)) for p in pdf_paths]
    df = spark.createDataFrame(rows)
    (df.write
       .mode("overwrite")
       .option("overwriteSchema", "true")
       .saveAsTable(TABLE))
    display(spark.table(TABLE).select("doc_id", "source_path", "raw_text"))
else:
    print("No PDFs yet. Upload some to the volume and rerun.")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why `unstructured` and not the alternatives (Q43)
# MAGIC
# MAGIC | Option | Verdict |
# MAGIC |---|---|
# MAGIC | `flask` | Web framework. Irrelevant. |
# MAGIC | `beautifulsoup` | HTML parser. Wrong file format. |
# MAGIC | `numpy` | Numeric arrays. Not a parser. |
# MAGIC | **`unstructured`** | **Correct — purpose-built PDF→text with tables and images.** |
