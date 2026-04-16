# Databricks notebook source
# MAGIC %md
# MAGIC # 08.04 — Secrets on endpoints + service principal auth (Q25, Q58, Q89)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q25 — pass secrets via env vars backed by Databricks Secrets

# COMMAND ----------

# First: create a secret scope + secret (run once)
# databricks secrets create-scope genai
# databricks secrets put-secret genai openai_key
# (or use the REST API / SDK)

from databricks.sdk import WorkspaceClient
from databricks.sdk.service.serving import EndpointCoreConfigInput, ServedEntityInput

w = WorkspaceClient()

# Recreate an endpoint with env_vars sourced from secrets (Q25 C ✅)
try:
    w.serving_endpoints.update_config(
        name="genai_rag_chain",
        served_entities=[
            ServedEntityInput(
                entity_name="genai.gold.rag_chain",
                entity_version="1",
                workload_size="Small",
                scale_to_zero_enabled=True,
                environment_vars={
                    "OPENAI_API_KEY": "{{secrets/genai/openai_key}}",
                },
            )
        ],
    )
except Exception as e:
    print(e)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why the distractors fail (Q25)
# MAGIC
# MAGIC | Wrong | Why |
# MAGIC |---|---|
# MAGIC | `spark.conf.set()` | Not available in a serving endpoint's Python runtime |
# MAGIC | Feature Store API | That's for ML features, not secrets |
# MAGIC | Plain text | Obvious leakage, violates security policy |

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q58 — service-principal auth for prod
# MAGIC
# MAGIC Use an access token belonging to a **service principal**:
# MAGIC - Audited
# MAGIC - Rotatable
# MAGIC - Not tied to a person who might leave
# MAGIC - Scopable to only the endpoints the app needs
# MAGIC
# MAGIC Don't use: OAuth M2M alone (too coarse), a workspace user's token (rotates on departure), a frequently-rotated PAT shared with a user (audit mess).

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q89 — which client does NOT auto-use session credentials?
# MAGIC
# MAGIC | Client | Auto-auth? |
# MAGIC |---|---|
# MAGIC | OpenAI client pointed at Databricks FM | ✅ |
# MAGIC | **`requests` via REST** | ❌ — you must set the Authorization header |
# MAGIC | MLflow Deployments SDK | ✅ |
# MAGIC | Databricks Python SDK | ✅ |
# MAGIC
# MAGIC Answer: **B — `requests` via REST.**
