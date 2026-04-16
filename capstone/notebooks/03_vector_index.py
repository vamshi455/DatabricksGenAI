# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 03 — Vector Search index with managed embeddings

# COMMAND ----------

# MAGIC %pip install -q databricks-vectorsearch>=0.40
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from databricks.vector_search.client import VectorSearchClient
vsc = VectorSearchClient()

ENDPOINT = "genai_vs_endpoint"
INDEX    = "genai.silver.doc_chunks_index"

try:
    vsc.create_endpoint(name=ENDPOINT, endpoint_type="STANDARD")
except Exception as e: print(e)
vsc.wait_for_endpoint(ENDPOINT, timeout=600)

try:
    idx = vsc.create_delta_sync_index(
        endpoint_name=ENDPOINT,
        source_table_name="genai.silver.doc_chunks",
        index_name=INDEX,
        pipeline_type="TRIGGERED",
        primary_key="chunk_id",
        embedding_source_column="chunk_text",
        embedding_model_endpoint_name="databricks-gte-large-en",
    )
except Exception as e:
    print(e)
    idx = vsc.get_index(endpoint_name=ENDPOINT, index_name=INDEX)

idx.wait_until_ready(timeout=600)
print("Index ready.")
