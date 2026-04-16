# Databricks notebook source
# MAGIC %md
# MAGIC # 07.03 — Which judges need `expected_response`? (Q99)
# MAGIC
# MAGIC Run each built-in judge individually and observe which fail when ground truth is missing.

# COMMAND ----------

# MAGIC %pip install -q mlflow>=2.14.0 databricks-agents>=0.5.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

import mlflow
import pandas as pd

eval_df = spark.table("genai.gold.eval_set").toPandas()

# A fake model that just echoes — good enough to exercise the judges
def dummy_predict(df): return [r + " (20 days)" for r in df["request"].tolist()]

# --- With expected_response: all judges work ---
with mlflow.start_run(run_name="judge-with-truth"):
    r1 = mlflow.evaluate(
        data=eval_df,
        predictions=dummy_predict,
        model_type="databricks-agent",
        targets="expected_response",
        evaluator_config={
            "databricks-agent": {
                "metrics": [
                    "correctness", "context_sufficiency",
                    "groundedness", "relevance_to_query",
                    "chunk_relevance", "guideline_adherence",
                ],
            },
        },
    )
print("Metrics with truth:", list(r1.metrics.keys()))

# --- Without expected_response: correctness + context_sufficiency return N/A ---
eval_no_truth = eval_df.drop(columns=["expected_response"])

with mlflow.start_run(run_name="judge-without-truth"):
    r2 = mlflow.evaluate(
        data=eval_no_truth,
        predictions=dummy_predict,
        model_type="databricks-agent",
        evaluator_config={
            "databricks-agent": {
                "metrics": [
                    "correctness", "context_sufficiency",       # will be N/A
                    "groundedness", "relevance_to_query",
                    "chunk_relevance", "guideline_adherence",
                ],
            },
        },
    )
print("Metrics without truth:", list(r2.metrics.keys()))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q99 answer table
# MAGIC
# MAGIC | Pair | Both need `expected_response`? |
# MAGIC |---|---|
# MAGIC | `correctness`, `groundedness` | no — groundedness does not |
# MAGIC | `guideline_adherence`, `chunk_relevance` | no — neither does |
# MAGIC | `relevance_to_query`, `chunk_relevance` | no — neither does |
# MAGIC | **`context_sufficiency`, `correctness`** | **✅ YES — Q99 D** |
