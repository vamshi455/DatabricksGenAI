-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 09.03 — Alerting thresholds on the inference table
-- MAGIC
-- MAGIC Schedule each of these as a Databricks SQL Alert (or Lakeview alert). They enforce the three metric families the exam validates.

-- COMMAND ----------

-- Alert 1: p95 latency > 5 seconds in the last 15 minutes (Q67 D)
SELECT percentile_approx(execution_time_ms, 0.95) AS p95_ms
FROM genai.gold.rag_chain_logs_payload
WHERE request_time >= current_timestamp() - INTERVAL 15 MINUTES;
-- Fire when p95_ms > 5000

-- COMMAND ----------

-- Alert 2: error rate > 2% over the last 15 minutes
SELECT sum(CASE WHEN status_code >= 400 THEN 1 ELSE 0 END) / count(*) AS err_rate
FROM genai.gold.rag_chain_logs_payload
WHERE request_time >= current_timestamp() - INTERVAL 15 MINUTES;
-- Fire when err_rate > 0.02

-- COMMAND ----------

-- Alert 3: throughput drop — rolling hourly count is < 50% of the same hour last week
WITH now AS (
  SELECT count(*) AS n FROM genai.gold.rag_chain_logs_payload
  WHERE request_time >= current_timestamp() - INTERVAL 1 HOURS
),
lw  AS (
  SELECT count(*) AS n FROM genai.gold.rag_chain_logs_payload
  WHERE request_time >= current_timestamp() - INTERVAL 169 HOURS
    AND request_time <  current_timestamp() - INTERVAL 168 HOURS
)
SELECT (SELECT n FROM now) / NULLIF((SELECT n FROM lw), 0) AS wow_ratio;
-- Fire when wow_ratio < 0.5

-- COMMAND ----------

-- Alert 4 (exam-aware): NOT acceptable as a monitoring signal — MMLU score (Q67 A)
-- We explicitly DO NOT write an alert on MMLU because MMLU is a static pre-deploy benchmark,
-- not a production signal on your traffic.
