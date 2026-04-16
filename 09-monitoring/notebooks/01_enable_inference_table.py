# Databricks notebook source
# MAGIC %md
# MAGIC # 09.01 — Enable Inference Tables (Q6, Q47, Q93)
# MAGIC
# MAGIC Turns on auto-logging of request/response pairs on a Model Serving endpoint. The single correct exam answer across Q6, Q47, Q93.

# COMMAND ----------

# MAGIC %pip install -q databricks-sdk>=0.30.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from databricks.sdk import WorkspaceClient
from databricks.sdk.service.serving import AutoCaptureConfigInput

w = WorkspaceClient()

ENDPOINT = "genai_rag_chain"  # from Module 08
CATALOG  = "genai"
SCHEMA   = "gold"
TABLE_PREFIX = "rag_chain_logs"   # table name: genai.gold.rag_chain_logs_payload

try:
    w.serving_endpoints.put_ai_gateway(
        name=ENDPOINT,
        inference_table_config={
            "enabled": True,
            "catalog_name": CATALOG,
            "schema_name": SCHEMA,
            "table_name_prefix": TABLE_PREFIX,
        },
    )
    print("Inference tables enabled.")
except Exception as e:
    # Older SDK path — fallback
    w.serving_endpoints.update_config(
        name=ENDPOINT,
        auto_capture_config=AutoCaptureConfigInput(
            enabled=True,
            catalog_name=CATALOG,
            schema_name=SCHEMA,
            table_name_prefix=TABLE_PREFIX,
        ),
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ## Peek the auto-created table

# COMMAND ----------

# Wait a few minutes + hit the endpoint so rows land
display(spark.table(f"{CATALOG}.{SCHEMA}.{TABLE_PREFIX}_payload").limit(5))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why it beats every distractor
# MAGIC
# MAGIC | Distractor | Problem |
# MAGIC |---|---|
# MAGIC | Proxy microservice between UI and endpoint | Reinvents logging, no governance |
# MAGIC | Log to stdout + ingest | Fragile, loses structure |
# MAGIC | User surveys | Qualitative, delayed, sparse |
# MAGIC | Vector Search / Lakeview / DBSQL | Not logging services |
# MAGIC | **Inference Tables** | **Managed, governed, auto-linked to endpoint** |
