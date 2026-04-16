# Databricks notebook source
# MAGIC %md
# MAGIC # 08.03 — Batch inference with `ai_query()` (Q101, Q110)
# MAGIC
# MAGIC - **Q101**: 1M tickets × ~250 tokens → `ai_query` calling a **Provisioned Throughput** endpoint. Large scale + predictable cost.
# MAGIC - **Q110**: ~200 rows/day → `ai_query` calling a **Pay-per-token** endpoint. No PT needed at tiny volume.

# COMMAND ----------

spark.sql("CREATE SCHEMA IF NOT EXISTS genai.bronze")
spark.sql("CREATE SCHEMA IF NOT EXISTS genai.gold")

spark.sql("""
CREATE OR REPLACE TABLE genai.bronze.tickets AS
SELECT * FROM VALUES
  (1, "The API returns 502 after 30 seconds. Restart fixed it temporarily. Assigned to Avery Tan, resolved in 4h."),
  (2, "Login flow fails on Safari 17.3. Root cause: cookie SameSite. Resolved by Priya Menon in 2h."),
  (3, "Batch job OOMs on dataset X. Increased memory; pending. Owner: Jordan Lee.")
AS t(ticket_id, ticket_text)
""")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Large-volume pattern (Q101) — provisioned throughput

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Replace 'my_pt_endpoint' with a real PT endpoint name in your workspace.
# MAGIC -- Q101's correct answer: ai_query() calling a Provisioned Throughput endpoint.
# MAGIC SELECT ticket_id,
# MAGIC        ai_query(
# MAGIC          'databricks-meta-llama-3-1-70b-instruct',
# MAGIC          CONCAT('Extract JSON with keys subject, time_to_resolution_hours, assigned_engineer from: ', ticket_text)
# MAGIC        ) AS extracted
# MAGIC FROM genai.bronze.tickets;

# COMMAND ----------

# MAGIC %md
# MAGIC ## Small-volume pattern (Q110) — pay-per-token schedule
# MAGIC
# MAGIC For ~200 rows/day schedule a nightly Databricks Job:
# MAGIC
# MAGIC ```sql
# MAGIC SELECT post_id,
# MAGIC        ai_query('databricks-dbrx-instruct',
# MAGIC                 CONCAT('Summarize and classify sentiment: ', post_text)) AS summary
# MAGIC FROM genai.bronze.social_posts
# MAGIC WHERE scraped_date = current_date();
# MAGIC ```
# MAGIC
# MAGIC Wrong Q110 answers:
# MAGIC - Download the model to a local cluster (C): cold start + infra cost > inference cost at this volume.
# MAGIC - OpenAI batch API (D): adds a 3rd-party contract for no reason when the model is already in-workspace.
