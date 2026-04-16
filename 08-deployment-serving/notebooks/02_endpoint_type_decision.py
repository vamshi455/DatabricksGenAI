# Databricks notebook source
# MAGIC %md
# MAGIC # 08.02 — Endpoint-type decision and rate limiting (Q37, Q73, Q75, Q105)

# COMMAND ----------

# MAGIC %pip install -q databricks-sdk>=0.30.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Rule of thumb
# MAGIC
# MAGIC | Scenario | Choose |
# MAGIC |---|---|
# MAGIC | Low volume, cost-sensitive, OK with shared queue | **Pay-per-token** (Q37) |
# MAGIC | High volume, SLAs required | **Provisioned Throughput** (Q75) |
# MAGIC | 3rd-party model, need cost control | **External Models** + rate limit (Q105) |

# COMMAND ----------

# MAGIC %md
# MAGIC ## Create a rate-limited endpoint (Q73, Q105)

# COMMAND ----------

from databricks.sdk import WorkspaceClient
from databricks.sdk.service.serving import (
    RateLimit, RateLimitKey, RateLimitRenewalPeriod,
)

w = WorkspaceClient()

# Suppose we already have an endpoint named genai_rag_chain. Add a rate limit:
try:
    w.serving_endpoints.put(
        name="genai_rag_chain",
        rate_limits=[
            RateLimit(calls=600, key=RateLimitKey.USER,
                      renewal_period=RateLimitRenewalPeriod.MINUTE),
            RateLimit(calls=5000, key=RateLimitKey.ENDPOINT,
                      renewal_period=RateLimitRenewalPeriod.MINUTE),
        ],
    )
    print("Rate limits applied.")
except Exception as e:
    print(e)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q73 — right answer
# MAGIC > "Configure rate limiting on the Foundation Model endpoints."
# MAGIC
# MAGIC Wrong: refusal prompts (Q73 A — LLMs cannot throttle themselves), staff reviews (Q73 B — human process for tech problem), pyfunc proxy (Q73 C — reinventing rate limiting).
# MAGIC
# MAGIC ## Q105 — right answer
# MAGIC > "Define and enforce an appropriate rate limit, measured by queries per minute, for the data science group's usage of the model serving endpoint."
# MAGIC
# MAGIC Wrong: output-token cap (A — doesn't control number of calls), monthly budget kill (C — disrupts users), schedule off (D — production breakage).
