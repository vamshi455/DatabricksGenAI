-- Databricks notebook source
-- MAGIC %md
-- MAGIC # Capstone 08 — Inference table + Lakeview dashboard queries
-- MAGIC After notebook 07 deploys the endpoint, run these in a DBSQL dashboard.

-- COMMAND ----------

-- Requests per hour
SELECT date_trunc('hour', CAST(request_time AS timestamp)) AS hour, count(*) AS requests
FROM genai.gold.snopen_assistant_logs_payload
WHERE request_time >= current_timestamp() - INTERVAL 24 HOURS
GROUP BY 1 ORDER BY 1;

-- COMMAND ----------

-- Latency p50/p95/p99
SELECT
  percentile_approx(execution_time_ms, 0.50) AS p50_ms,
  percentile_approx(execution_time_ms, 0.95) AS p95_ms,
  percentile_approx(execution_time_ms, 0.99) AS p99_ms
FROM genai.gold.snopen_assistant_logs_payload
WHERE request_time >= current_timestamp() - INTERVAL 1 HOURS;

-- COMMAND ----------

-- Refusal rate (we expect some refusals; verify the scope limiter still fires)
SELECT
  count(*)                                               AS total,
  sum(CASE WHEN response LIKE 'I can only help with SnoPen AI topics.%' THEN 1 ELSE 0 END) AS refusals,
  sum(CASE WHEN response LIKE 'I can only help with SnoPen AI topics.%' THEN 1 ELSE 0 END) / count(*) AS refusal_rate
FROM genai.gold.snopen_assistant_logs_payload
WHERE request_time >= current_timestamp() - INTERVAL 24 HOURS;
