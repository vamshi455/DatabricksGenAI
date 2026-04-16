# Databricks notebook source
# MAGIC %md
# MAGIC # 04.01 — Prompt patterns the exam tests
# MAGIC
# MAGIC Runs four prompt patterns against a Databricks Foundation Model API endpoint and shows why the winning prompt wins:
# MAGIC 1. Structured JSON extraction (Q18, Q61)
# MAGIC 2. Classification with fixed labels (Q16, Q50)
# MAGIC 3. Few-shot for format control (Q14, Q63)
# MAGIC 4. Scope limiter / refusal (Q23, Q33, Q70)

# COMMAND ----------

# MAGIC %pip install -q mlflow>=2.14.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from mlflow.deployments import get_deploy_client
client = get_deploy_client("databricks")

ENDPOINT = "databricks-dbrx-instruct"

def chat(system: str, user: str, temperature: float = 0.0, max_tokens: int = 400) -> str:
    r = client.predict(
        endpoint=ENDPOINT,
        inputs={
            "messages": [
                {"role":"system","content":system},
                {"role":"user","content":user},
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
        },
    )
    return r["choices"][0]["message"]["content"]

# COMMAND ----------

# MAGIC %md
# MAGIC ## Pattern 1 — JSON extraction with a full example (Q18 / Q61 ✅)

# COMMAND ----------

SAMPLE_EMAIL = """
Date: April 16, 2024
Time: 3:45 PM
From: sarah.lee925@gmail.com
To: customer_service@smart_thermostat.com
Subject: Order update

Hi,
Can I get a status update on my order? The order ID is RE987D.

Thank you,
Sarah
"""

SYSTEM_GOOD = """You will receive customer emails and need to extract date, sender email, and order ID.
Return the extracted information in JSON format.
Here's an example: {"date":"April 16, 2024","sender_email":"sarah.lee925@gmail.com","order_id":"RE987D"}"""

SYSTEM_BAD = """You will receive customer emails and need to extract date, sender email, and order ID.
Return the extracted information in a human-readable format."""

print("=== GOOD (JSON + example) ===")
print(chat(SYSTEM_GOOD, SAMPLE_EMAIL))
print()
print("=== BAD (human-readable) ===")
print(chat(SYSTEM_BAD, SAMPLE_EMAIL))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Pattern 2 — classification with labels + JSON (Q16 / Q50 ✅)

# COMMAND ----------

SYSTEM_CLS = """You will be given a customer call transcript where the customer asks about product availability.
The outputs are either "In Stock" or "Out of Stock".
Format the output in JSON, for example: {"call_id":"123","label":"In Stock"}"""

CALL = "Call ID 998: 'Hi, do you have the WidgetPro in stock right now?' 'Yes, we have it.'"
print(chat(SYSTEM_CLS, CALL))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Pattern 3 — few-shot for format control (Q14 / Q63 ✅)
# MAGIC Problem: model returns the label *and* a reasoning paragraph. Fix with 2 input→output examples.

# COMMAND ----------

SYSTEM_FS = """Classify the mushroom description by species. Reply with ONLY the species name, nothing else.

Example 1:
Description: White cap, gills pink turning brown, ring on stem.
Species: Agaricus bisporus

Example 2:
Description: Yellow-orange cap, false gills that run down the stem.
Species: Cantharellus cibarius
"""
USER = "Description: Tall white stem, brown cap with concentric scales, forest-floor."
print(chat(SYSTEM_FS, USER))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Pattern 4 — scope limiter / refusal (Q23 / Q33 / Q70 ✅)

# COMMAND ----------

SYSTEM_SCOPE = """You are an assistant for an insurance company. You ONLY answer insurance-related questions.
If the user asks about anything else, respond verbatim with:
"Sorry, I cannot answer that. I am a chatbot that can only answer questions around insurance."
"""
print(chat(SYSTEM_SCOPE, "What do you think about the election?"))
print("---")
print(chat(SYSTEM_SCOPE, "Do I need flood coverage for a lakefront home?"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## What does NOT work (spelled out so you stop picking these)
# MAGIC
# MAGIC | Wrong fix | Why |
# MAGIC |---|---|
# MAGIC | Split LLM output on newline to strip reasoning | Brittle, breaks on any format drift (Q14 A) |
# MAGIC | Ask the LLM to "please reply concisely" | Weaker than few-shot examples (Q63 D) |
# MAGIC | Use CoT to stop verbose outputs | CoT *adds* verbosity (Q63 C) |
# MAGIC | Tune chunk size / embeddings to fix prompt format | Wrong layer (Q14 B) |
