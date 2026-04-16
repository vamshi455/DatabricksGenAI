# Databricks notebook source
# MAGIC %md
# MAGIC # 10.02 — Mosaic AI Gateway inference-time guardrails (Q102)
# MAGIC
# MAGIC Q102 correct answer:
# MAGIC > "At inference time, Faster Iteration: implementing on input or output tokens requires no model retraining."
# MAGIC
# MAGIC AI Gateway applies guardrails between the caller and the model — you can update rules and safety filters without touching the model.

# COMMAND ----------

# MAGIC %pip install -q databricks-sdk>=0.30.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from databricks.sdk import WorkspaceClient

w = WorkspaceClient()
ENDPOINT = "genai_rag_chain"

try:
    w.serving_endpoints.put_ai_gateway(
        name=ENDPOINT,
        guardrails={
            "input": {
                "safety": {"enabled": True},
                "valid_topics": ["human resources","benefits","company policy"],
                "pii": {"behavior": "BLOCK"},
            },
            "output": {
                "safety": {"enabled": True},
                "pii": {"behavior": "MASK"},
            },
        },
        # Also turn on inference tables while we're here (Module 09)
        inference_table_config={
            "enabled": True,
            "catalog_name": "genai",
            "schema_name":  "gold",
            "table_name_prefix": "rag_chain_logs",
        },
    )
    print("Gateway guardrails applied.")
except Exception as e:
    print(e)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why inference-time wins over inside-the-model (Q102 spelled out)
# MAGIC
# MAGIC | Axis | Inference-time (Gateway) | Inside-the-model (fine-tune) |
# MAGIC |---|---|---|
# MAGIC | Time to roll a new rule | minutes | retraining cycle |
# MAGIC | Cost to change rule | near zero | GPU hours |
# MAGIC | Portability across apps | ✅ same guardrail on any endpoint | ❌ baked into one model |
# MAGIC | Per-call latency | small add | none |
# MAGIC
# MAGIC The exam's "faster iteration" phrasing corresponds directly to answer A.
