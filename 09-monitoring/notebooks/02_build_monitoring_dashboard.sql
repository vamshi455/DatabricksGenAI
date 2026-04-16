-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 09.02 — Lakeview dashboard queries over the inference table
-- MAGIC
-- MAGIC Copy each query into a Lakeview dashboard widget. Covers the 3 metric families the exam validates (Q3, Q40, Q67, Q92):
-- MAGIC - Operational (throughput, latency, errors)
-- MAGIC - Quality (factual accuracy, diversity)

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Operational — throughput per hour

-- COMMAND ----------

SELECT date_trunc('hour', date_parse(request_time, "yyyy-MM-dd'T'HH:mm:ss.SSSXXX")) AS hour,
       count(*)                                                AS requests
FROM genai.gold.rag_chain_logs_payload
WHERE request_time >= current_timestamp() - INTERVAL 24 HOURS
GROUP BY 1
ORDER BY 1;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Operational — latency (p50 / p95)

-- COMMAND ----------

SELECT percentile_approx(execution_time_ms, 0.50) AS p50_ms,
       percentile_approx(execution_time_ms, 0.95) AS p95_ms,
       percentile_approx(execution_time_ms, 0.99) AS p99_ms
FROM genai.gold.rag_chain_logs_payload
WHERE request_time >= current_timestamp() - INTERVAL 1 HOURS;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Operational — error rate

-- COMMAND ----------

SELECT status_code, count(*) AS n
FROM genai.gold.rag_chain_logs_payload
WHERE request_time >= current_timestamp() - INTERVAL 1 HOURS
GROUP BY 1;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Quality — top user questions (sample for manual review)

-- COMMAND ----------

SELECT get_json_object(request, '$.question') AS question,
       count(*)                               AS freq
FROM genai.gold.rag_chain_logs_payload
WHERE request_time >= current_timestamp() - INTERVAL 24 HOURS
GROUP BY 1
ORDER BY freq DESC
LIMIT 50;

-- COMMAND ----------

-- MAGIC %md
-- MAGIC ## Quality — diversity of responses (distinct ratio)
-- MAGIC Q40: relevant for engagement-driven bots.

-- COMMAND ----------

SELECT count(DISTINCT response) / count(*) AS distinct_response_ratio
FROM genai.gold.rag_chain_logs_payload
WHERE request_time >= current_timestamp() - INTERVAL 24 HOURS;
