# Databricks notebook source
# MAGIC %md
# MAGIC # 10.03 — DASF mitigation for model-inversion attacks (Q90)
# MAGIC
# MAGIC Scenario: a customer-facing fine-tuned LLM contains proprietary training data. Attackers may try to reconstruct that data from outputs.
# MAGIC
# MAGIC Correct DASF mitigation: **AI guardrails for compliance enforcement**, not ACLs or Feature Store or ABAC (those control *access to the model*, not what the model outputs).

# COMMAND ----------

# MAGIC %pip install -q databricks-sdk>=0.30.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from databricks.sdk import WorkspaceClient
w = WorkspaceClient()

ENDPOINT = "genai_rag_chain"

# Apply compliance-focused guardrails at the Gateway layer
try:
    w.serving_endpoints.put_ai_gateway(
        name=ENDPOINT,
        guardrails={
            "input": {
                # Block obvious data-extraction probing patterns
                "valid_topics": ["human resources", "benefits", "company policy"],
            },
            "output": {
                # Block leaking PII / proprietary patterns
                "pii": {"behavior": "BLOCK"},
                "safety": {"enabled": True},
            },
        },
    )
    print("Compliance guardrails applied (Q90).")
except Exception as e:
    print(e)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why the other DASF options fail for model inversion
# MAGIC
# MAGIC | Option | Problem |
# MAGIC |---|---|
# MAGIC | B. ACLs on models | Controls *who* calls the model, not *what it says* |
# MAGIC | C. Feature Store | Protects features at rest, not model outputs |
# MAGIC | D. ABAC | Access control, not output control |
# MAGIC | **A. AI guardrails** | **Filters outputs → can block reconstruction patterns** |
