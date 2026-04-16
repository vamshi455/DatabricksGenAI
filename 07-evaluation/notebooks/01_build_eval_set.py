# Databricks notebook source
# MAGIC %md
# MAGIC # 07.01 — Build the evaluation set
# MAGIC
# MAGIC A golden Delta table at `genai.gold.eval_set` with the columns Mosaic AI Agent Evaluation expects:
# MAGIC - `request` — the user question
# MAGIC - `expected_response` — the ground-truth answer (required for `correctness` + `context_sufficiency`)
# MAGIC - `expected_retrieved_context` — list of chunks/doc ids that SHOULD be retrieved (optional, enables retrieval metrics)

# COMMAND ----------

spark.sql("CREATE SCHEMA IF NOT EXISTS genai.gold")

rows = [
    (
        "How many vacation days do employees get?",
        "Employees receive 20 days of paid vacation per year.",
        [{"doc_uri":"/Volumes/genai/bronze/source_docs/a.pdf","content":"Vacation is 20 days."}]
    ),
    (
        "What is our 401k match?",
        "We match 401k contributions up to 6% of base salary.",
        [{"doc_uri":"/Volumes/genai/bronze/source_docs/b.pdf","content":"We offer 401k matching up to 6%."}]
    ),
    (
        "Can I work remotely?",
        "Yes, remote work is allowed.",
        [{"doc_uri":"/Volumes/genai/bronze/source_docs/a.pdf","content":"Remote work is allowed."}]
    ),
]

df = spark.createDataFrame(rows,
    "request STRING, expected_response STRING, expected_retrieved_context ARRAY<STRUCT<doc_uri: STRING, content: STRING>>")

(df.write.mode("overwrite").option("overwriteSchema","true")
   .saveAsTable("genai.gold.eval_set"))

display(spark.table("genai.gold.eval_set"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why `expected_response` matters
# MAGIC Without it, `correctness` and `context_sufficiency` judges cannot run (Q99 ✅). The other judges (`groundedness`, `relevance_to_query`, `guideline_adherence`, `chunk_relevance`) still work.
