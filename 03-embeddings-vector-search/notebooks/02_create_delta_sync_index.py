# Databricks notebook source
# MAGIC %md
# MAGIC # 03.02 — Create a Delta Sync Vector Search index (managed embeddings)
# MAGIC
# MAGIC Covers Q24 and Q97 A. Produces a production-shape index over the chunks written in Module 02.

# COMMAND ----------

# MAGIC %pip install -q databricks-vectorsearch>=0.40
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from databricks.vector_search.client import VectorSearchClient

ENDPOINT_NAME = "genai_vs_endpoint"
SOURCE_TABLE  = "genai.silver.doc_chunks"
INDEX_NAME    = "genai.silver.doc_chunks_index"

# Managed embeddings: use a Databricks-hosted embedding model via Foundation Model API
EMBED_MODEL   = "databricks-gte-large-en"

vsc = VectorSearchClient()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1 — create endpoint (Q24 set-up)

# COMMAND ----------

try:
    vsc.create_endpoint(name=ENDPOINT_NAME, endpoint_type="STANDARD")
except Exception as e:
    print(f"Endpoint already exists or creation pending: {e}")

vsc.wait_for_endpoint(ENDPOINT_NAME, timeout=600)
print("Endpoint ready.")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2 — create the Delta Sync index with managed embeddings (Q24 ✅)
# MAGIC
# MAGIC The correct next call after `create_endpoint(...)` is **`create_delta_sync_index()`**, not `similarity_search()` and not `get_index()` (which would fail because the index doesn't exist yet).

# COMMAND ----------

index = vsc.create_delta_sync_index(
    endpoint_name=ENDPOINT_NAME,
    source_table_name=SOURCE_TABLE,
    index_name=INDEX_NAME,
    pipeline_type="TRIGGERED",          # or "CONTINUOUS" for low-latency sync
    primary_key="chunk_id",
    embedding_source_column="chunk_text",
    embedding_model_endpoint_name=EMBED_MODEL,
)
print(index.describe())

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3 — query it

# COMMAND ----------

index.wait_until_ready(timeout=600)
results = index.similarity_search(
    query_text="How many vacation days do we get?",
    columns=["chunk_id", "chunk_text", "source_path"],
    num_results=3,
)
display(results["result"]["data_array"])

# COMMAND ----------

# MAGIC %md
# MAGIC ## Self-managed embeddings (the alternative path, Q97 B discussion)
# MAGIC
# MAGIC ```python
# MAGIC # If you precompute embeddings yourself into a `embedding` column:
# MAGIC vsc.create_delta_sync_index(
# MAGIC     endpoint_name=ENDPOINT_NAME,
# MAGIC     source_table_name="genai.silver.doc_chunks_self",
# MAGIC     index_name="genai.silver.doc_chunks_self_index",
# MAGIC     pipeline_type="TRIGGERED",
# MAGIC     primary_key="chunk_id",
# MAGIC     embedding_dimension=1024,
# MAGIC     embedding_vector_column="embedding",
# MAGIC )
# MAGIC ```
# MAGIC
# MAGIC Q97 picks **managed** (A) because the prompt says *"use an embedding model served via Databricks Model Serving endpoint to automatically compute embeddings during sync."*

# COMMAND ----------

# MAGIC %md
# MAGIC ## Direct Access Index — when to use
# MAGIC
# MAGIC `vsc.create_direct_access_index(...)` when there is no Delta source (e.g., you push records via the API from an external system). Not correct for Q24 or Q97.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q104 — why index creation can fail
# MAGIC
# MAGIC If you forget `delta.enableChangeDataFeed=true` on the source table, `create_delta_sync_index` fails. Fix in one line:
# MAGIC
# MAGIC ```sql
# MAGIC ALTER TABLE genai.silver.doc_chunks SET TBLPROPERTIES (delta.enableChangeDataFeed = true);
# MAGIC ```
