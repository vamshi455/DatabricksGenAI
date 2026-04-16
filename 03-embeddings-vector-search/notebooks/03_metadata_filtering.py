# Databricks notebook source
# MAGIC %md
# MAGIC # 03.03 — Metadata filtering for date / topic (Q74)
# MAGIC
# MAGIC Scenario: "Tell me about monster truck news around January 5th 1992, within 10 days."
# MAGIC
# MAGIC Wrong approaches (Q74 distractors): separate indexes per topic, 10-day-block partitioning, pass raw query only.
# MAGIC Correct approach: **add metadata columns to the source table and use filters at query time.**

# COMMAND ----------

from databricks.vector_search.client import VectorSearchClient

ENDPOINT_NAME = "genai_vs_endpoint"
SOURCE_TABLE  = "genai.silver.news_chunks"   # articles table with `date`, `topic`
INDEX_NAME    = "genai.silver.news_chunks_index"

# COMMAND ----------

# MAGIC %md
# MAGIC ## Build a minimal news chunks table with metadata columns
# MAGIC Include `date` and `topic` columns on the source Delta table so they become metadata on the index automatically.

# COMMAND ----------

from pyspark.sql import functions as F

news = spark.createDataFrame([
    ("n1", "1992-01-03", "monster-trucks", "Bigfoot won the arena challenge in Detroit.", "a.txt"),
    ("n2", "1992-01-05", "monster-trucks", "Gravedigger unveiled a new V8 engine setup.", "b.txt"),
    ("n3", "1992-01-18", "monster-trucks", "Season finals announced for March.",         "c.txt"),
    ("n4", "1992-01-07", "politics",       "New tariff bill debated in Congress.",        "d.txt"),
], "chunk_id STRING, date STRING, topic STRING, chunk_text STRING, source_path STRING")

(news.write.mode("overwrite")
     .option("delta.enableChangeDataFeed","true")
     .saveAsTable(SOURCE_TABLE))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Create the index — metadata columns come along automatically

# COMMAND ----------

vsc = VectorSearchClient()
try:
    idx = vsc.create_delta_sync_index(
        endpoint_name=ENDPOINT_NAME,
        source_table_name=SOURCE_TABLE,
        index_name=INDEX_NAME,
        pipeline_type="TRIGGERED",
        primary_key="chunk_id",
        embedding_source_column="chunk_text",
        embedding_model_endpoint_name="databricks-gte-large-en",
    )
except Exception as e:
    print(e)
    idx = vsc.get_index(endpoint_name=ENDPOINT_NAME, index_name=INDEX_NAME)

idx.wait_until_ready(timeout=600)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Query with a date-range metadata filter

# COMMAND ----------

res = idx.similarity_search(
    query_text="Tell me about monster truck news around January 5th 1992",
    columns=["chunk_id","date","topic","chunk_text"],
    filters={
        "topic": "monster-trucks",
        "date":  {"$gte":"1991-12-26","$lte":"1992-01-15"},
    },
    num_results=5,
)
display(res["result"]["data_array"])

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why the wrong answers lose
# MAGIC
# MAGIC | Distractor | Why |
# MAGIC |---|---|
# MAGIC | Separate indexes by topic with a router | Combinatorial explosion, no help for *date* part of the query |
# MAGIC | Pass query directly, no filter | Date/topic constraints ignored, returns irrelevant |
# MAGIC | 10-day partition blocks | Brittle — off-by-one at block boundaries |
