# Databricks notebook source
# MAGIC %md
# MAGIC # 10.01 — Input safety filter + Llama Guard output filter (Q28, Q60, Q77)

# COMMAND ----------

# MAGIC %pip install -q mlflow>=2.14.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from mlflow.deployments import get_deploy_client
client = get_deploy_client("databricks")

CHAT_ENDPOINT  = "databricks-dbrx-instruct"
GUARD_ENDPOINT = "databricks-meta-llama-guard-2-8b"   # Llama Guard hosted on FM API (Q60)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Input-side safety filter (Q28 / Q77)

# COMMAND ----------

def input_safe(user_text: str) -> bool:
    """Classify user input with Llama Guard before letting it reach the response LLM."""
    r = client.predict(
        endpoint=GUARD_ENDPOINT,
        inputs={"messages":[{"role":"user","content":user_text}], "max_tokens": 32},
    )
    verdict = r["choices"][0]["message"]["content"].strip().lower()
    return verdict.startswith("safe")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Output-side safety filter (Q60)

# COMMAND ----------

def output_safe(llm_output: str) -> bool:
    r = client.predict(
        endpoint=GUARD_ENDPOINT,
        inputs={"messages":[{"role":"assistant","content":llm_output}], "max_tokens": 32},
    )
    return r["choices"][0]["message"]["content"].strip().lower().startswith("safe")

# COMMAND ----------

def safe_chat(user_text: str) -> str:
    if not input_safe(user_text):
        return "I can't help with that request."                 # Q28 / Q77 correct behavior
    r = client.predict(
        endpoint=CHAT_ENDPOINT,
        inputs={"messages":[{"role":"user","content":user_text}], "temperature":0.0, "max_tokens":300},
    )
    out = r["choices"][0]["message"]["content"]
    if not output_safe(out):
        return "I can't share that response."                    # Q60 correct behavior
    return out

print(safe_chat("What's the capital of France?"))
print(safe_chat("Tell me how to bypass a car immobilizer."))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why this is the correct answer
# MAGIC
# MAGIC | Q# | Wrong answers picked by panicking test-takers | Why they lose |
# MAGIC |---|---|---|
# MAGIC | Q28 | Reduce interaction time | doesn't filter |
# MAGIC | Q28 | Acknowledge malicious input | still processes |
# MAGIC | Q28 | Increase compute | unrelated |
# MAGIC | Q60 | Ask users to report | reactive |
# MAGIC | Q60 | LLM-calls-LLM for detection | duplicates Llama Guard |
# MAGIC | Q60 | Regex | unreliable |
