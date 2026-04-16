# Module 09 — Production Monitoring

## Why this module exists
Q6, Q47, Q93 all have the same answer: **Inference Tables**. The exam wants you to stop reaching for DIY microservices, proxy services, or stdout scrapers when a governed Databricks feature exists.

---

## Inference Tables (Q6, Q47, Q93)

An Inference Table is a Delta table automatically created (or attached to an existing endpoint) that logs every request/response on a Model Serving endpoint. Once on, downstream dashboards and monitoring pipelines just read from that Delta table.

**Right answer pattern** across Q6, Q47, Q93:
> "Enable Inference Tables and display key metrics from the logged request/response pairs in a dashboard."

Wrong patterns the exam recycles:
- Microservice proxy between UI and endpoint (Q6 C, Q93 C): reinvents logging.
- Log to stdout and ingest into a Delta table (Q93 B): fragile, governance-poor.
- Periodic user surveys (Q93 D): qualitative, not monitoring.
- Lakeview / DBSQL / Vector Search (Q6 B, C, A): not logging services at all.

---

## What to actually monitor (Q3, Q40, Q67)

Production metrics the exam validates as legitimate:

| Metric | Legitimate for… |
|---|---|
| **Requests per unit time** (throughput) | any prod app (Q3 ✅, Q67 B ✅) |
| **Factual accuracy of responses** | customer-service apps (Q67 C ✅) |
| **LLM response latency** | any prod app (Q67 D ✅) |
| **Diversity of responses** | engagement-driven apps, gaming bots (Q40 ✅) |

Do NOT monitor:
- MMLU score (Q67 A) — base-model benchmark, static
- Training perplexity (Q3 C) — pre-deploy artifact
- HuggingFace leaderboard number (Q3 D) — unrelated to your traffic
- Energy per query (Q3 B) — not a quality signal

---

## Mosaic AI Agent Framework auto-captured metrics (Q92)

> **Operational metrics** like request volume, latency, and errors are automatically captured by default when the agent is deployed via the Mosaic AI Agent Framework.

Quality metrics (correctness, guideline adherence) are NOT automatic — you have to run evaluation separately.

---

## Evaluation phase vs monitoring phase (Q106)

| | Evaluation phase | Monitoring phase |
|---|---|---|
| **Data source** | Curated eval dataset (Module 07) | Inference tables on prod traffic |
| **Tool** | Mosaic AI Agent Evaluation, `mlflow.evaluate` | Lakeview dashboards, alerting |
| **Purpose** | Pre-prod readiness | Online drift / regression detection |

Q106 ✅: "Evaluation uses Mosaic AI Agent Evaluation and an evaluation dataset; monitoring relies on inference tables as source data for creating a metrics profile."

---

## Deliverables

1. `01_enable_inference_table.py` — turn on inference tables on the endpoint from Module 08
2. `02_build_monitoring_dashboard.sql` — a Lakeview/DBSQL dashboard over the inference table
3. `03_alerting_queries.sql` — quality thresholds (latency p95, error rate, low-confidence rate)
