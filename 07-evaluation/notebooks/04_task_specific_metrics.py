# Databricks notebook source
# MAGIC %md
# MAGIC # 07.04 — Task-specific metrics (Q1, Q40, Q62, Q67)
# MAGIC
# MAGIC - **Translation** → BLEU (Q62 ✅)
# MAGIC - **Retrieval quality** → NDCG / recall (Q1 ✅)
# MAGIC - **Engagement on a gaming bot** → Diversity of responses (Q40 ✅)
# MAGIC - **Do NOT** use MMLU for prod customer-service monitoring (Q67 ✅)

# COMMAND ----------

# MAGIC %pip install -q sacrebleu>=2.4.0 numpy
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

# MAGIC %md
# MAGIC ## BLEU for translation (Q62)

# COMMAND ----------

import sacrebleu

hypotheses = [
    "The cat sits on the mat.",
    "She went to the market yesterday.",
]
references = [[
    "The cat is on the mat.",
    "She went to the market yesterday afternoon.",
]]
print("BLEU:", sacrebleu.corpus_bleu(hypotheses, references).score)

# COMMAND ----------

# MAGIC %md
# MAGIC ## NDCG for retrieval (Q1)

# COMMAND ----------

import math

def dcg(rels):
    return sum((2**r - 1) / math.log2(i+2) for i, r in enumerate(rels))

def ndcg(retrieved_rels, ideal_rels):
    return dcg(retrieved_rels) / dcg(ideal_rels) if dcg(ideal_rels) else 0.0

# e.g., chunking strategy A retrieval scored 3,2,0,0 vs ideal 3,2,1,0
print("NDCG:", ndcg([3,2,0,0], [3,2,1,0]))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Diversity for engagement (Q40)
# MAGIC Distinct-n ratio on a sample of responses — higher = more diverse.

# COMMAND ----------

from collections import Counter

def distinct_n(responses: list[str], n: int = 2) -> float:
    grams = []
    for r in responses:
        toks = r.split()
        grams += [tuple(toks[i:i+n]) for i in range(len(toks)-n+1)]
    return len(set(grams)) / max(len(grams), 1)

sample_responses = [
    "Great play, keep it up!",
    "Nice goal! You're on fire.",
    "Great play, keep it up!",
    "Try a bank shot next time.",
]
print("distinct-2:", distinct_n(sample_responses, 2))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q67 — metrics NOT to use for customer-service prod monitoring
# MAGIC
# MAGIC | Metric | Appropriate for prod customer-service? |
# MAGIC |---|---|
# MAGIC | MMLU score | ❌ — base-model benchmark, static, unrelated to your traffic |
# MAGIC | Number of customer inquiries per unit time | ✅ throughput |
# MAGIC | Factual accuracy of the response | ✅ quality |
# MAGIC | Time taken for LLM to generate a response | ✅ latency |
# MAGIC
# MAGIC Q67 answer: **A — MMLU score is NOT a prod metric.**
