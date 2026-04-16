# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 09 — Gateway guardrails + Llama Guard belt-and-suspenders

# COMMAND ----------

# MAGIC %pip install -q databricks-sdk>=0.30.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from databricks.sdk import WorkspaceClient
w = WorkspaceClient()
ENDPOINT = "snopen-assistant"  # name from `agents.deploy` in notebook 07

try:
    w.serving_endpoints.put_ai_gateway(
        name=ENDPOINT,
        guardrails={
            "input": {
                "safety": {"enabled": True},
                "valid_topics": ["snopen ai", "benefits", "human resources", "products", "company policy"],
                "pii": {"behavior": "BLOCK"},
            },
            "output": {
                "safety": {"enabled": True},
                "pii": {"behavior": "MASK"},
            },
        },
        inference_table_config={
            "enabled": True,
            "catalog_name": "genai",
            "schema_name": "gold",
            "table_name_prefix": "snopen_assistant_logs",
        },
        rate_limits=[{"calls": 600, "key": "user", "renewal_period": "minute"}],
    )
    print("Gateway guardrails + inference table + rate limit applied.")
except Exception as e:
    print(e)
