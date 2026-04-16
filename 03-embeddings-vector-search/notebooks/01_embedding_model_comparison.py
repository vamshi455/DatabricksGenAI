# Databricks notebook source
# MAGIC %md
# MAGIC # 03.01 — Compare embedding models the right way
# MAGIC
# MAGIC Goals (Q48, Q65, Q69, Q83):
# MAGIC - Evaluate retrieval quality via **cosine similarity on a labeled test set**, not BLEU/ROUGE/MTEB-score-alone.
# MAGIC - Compare a general-purpose model vs a domain-specific one.

# COMMAND ----------

# MAGIC %pip install -q sentence-transformers>=3.0.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from sentence_transformers import SentenceTransformer, util

# Held-out eval set: (query, relevant_doc, irrelevant_doc)
eval_set = [
    ("How many vacation days do employees get?",
     "Our company offers 20 days of paid vacation per year.",
     "The company was founded in 1992."),
    ("When was the company founded?",
     "The company was founded in 1992 in Boston.",
     "Our company offers 20 days of paid vacation per year."),
    ("What is the 401k matching percentage?",
     "We match 401k contributions up to 6% of base salary.",
     "Remote work is allowed on Tuesdays and Thursdays."),
]

def mean_separation(model_name: str) -> float:
    """Return (avg relevant_score - avg irrelevant_score). Higher is better."""
    m = SentenceTransformer(model_name)
    sep = []
    for q, rel, irr in eval_set:
        q_e, r_e, i_e = m.encode([q, rel, irr])
        sep.append(float(util.cos_sim(q_e, r_e) - util.cos_sim(q_e, i_e)))
    return sum(sep) / len(sep)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Compare two models
# MAGIC Small general-purpose vs a larger model. Trace the Q65/Q69 lesson: for domain-matched data you'd want a model trained on that domain; here both are general, so the larger one usually wins but at ~10x the hosting cost.

# COMMAND ----------

results = {}
for model in ["sentence-transformers/all-MiniLM-L6-v2", "BAAI/bge-small-en-v1.5"]:
    results[model] = mean_separation(model)
for m, s in results.items():
    print(f"{m:60s} separation={s:.3f}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Interpretation template
# MAGIC
# MAGIC Pick by, in order:
# MAGIC 1. Domain of training data (Q65, Q69) — not available from leaderboard numbers.
# MAGIC 2. Task type (Q83 — code models for code).
# MAGIC 3. Parameter count / hosting cost (Q83 B).
# MAGIC 4. Then and only then: MTEB leaderboard as a tie-breaker.
# MAGIC
# MAGIC Q8 trap worth re-reading: when chunks are ≤512 tokens, a 384-dim / 0.13 GB model beats a 4096-dim / 14 GB model on cost and latency, and retrieval quality is usually indistinguishable.
