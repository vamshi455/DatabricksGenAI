# Databricks notebook source
# MAGIC %md
# MAGIC # 04.02 — Model selection comparison
# MAGIC
# MAGIC Runs the same three prompts against three hosted endpoints to make the "pick the right model" lesson concrete (Q9, Q17, Q42, Q45, Q46, Q53).

# COMMAND ----------

from mlflow.deployments import get_deploy_client
client = get_deploy_client("databricks")

ENDPOINTS = [
    "databricks-dbrx-instruct",           # long context, general (Q45 DBRX-style)
    "databricks-meta-llama-3-1-70b-instruct",  # general chat (Q17 Llama-70B class)
    "databricks-mixtral-8x7b-instruct",   # MoE, smaller param active count
]

PROMPTS = [
    ("code_gen", "Write a Python function that returns the nth Fibonacci number efficiently."),
    ("summary",  "Summarize: Databricks Vector Search uses managed embeddings when a Delta source has a text column."),
    ("reasoning","If it takes 3 machines 3 minutes to make 3 widgets, how many minutes for 100 machines to make 100 widgets?"),
]

def call(endpoint, prompt):
    r = client.predict(
        endpoint=endpoint,
        inputs={"messages":[{"role":"user","content":prompt}],
                "temperature":0.0,"max_tokens":300},
    )
    return r["choices"][0]["message"]["content"]

for name, p in PROMPTS:
    print(f"\n========== {name.upper()} ==========")
    for e in ENDPOINTS:
        try:
            out = call(e, p)
            print(f"\n--- {e} ---\n{out[:400]}")
        except Exception as ex:
            print(f"{e}: not available in this workspace ({ex})")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Model selection cheat sheet (exam)
# MAGIC
# MAGIC | Need | Pick | Why |
# MAGIC |---|---|---|
# MAGIC | Code generation (multi-lang, quality first) | **CodeLlama-34B-Instruct-hf** (Q42, Q53) | task-specific training on code |
# MAGIC | Speech-to-text, fast | **Whisper-large-v3 (1.6B)** (Q46) | purpose-built STT |
# MAGIC | Long context OSS | **DBRX** (Q45) | 32k+ context, open weights |
# MAGIC | Confidential regulated data | **Llama2-70B self-hosted** (Q17) | no 3rd-party transmission |
# MAGIC | Cost-conscious cancer startup | **smaller domain-specific LLM** (Q9) | right-sized for cost |
# MAGIC | Embedding (not an LLM at all!) | `databricks-gte-large-en` | don't confuse with generation — Q42 B trap |

# COMMAND ----------

# MAGIC %md
# MAGIC ## Licensing / training-data reading (Q12, Q49, Q69)
# MAGIC When picking a model from HuggingFace:
# MAGIC 1. Read the model card's **training data** description — must match your domain (Q69).
# MAGIC 2. Check the **license** — only use openly-licensed data OR data you have explicit consent for (Q12, Q49).
# MAGIC 3. Reach out to curators **before** you use it, not after (Q12 D is wrong).
