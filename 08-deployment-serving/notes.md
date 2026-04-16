# Module 08 — Deployment & Model Serving

## Why this module exists
Exam takes deployment seriously: endpoint-type choice (Q37, Q75, Q105), the canonical MLflow→UC→Serving flow (Q36, Q66), rate limiting (Q73), secrets (Q25), and batch inference with `ai_query` (Q101, Q110). All testable in isolation.

---

## Canonical deployment path (Q36 ✅)

**Log model with MLflow → directly register to Unity Catalog using the MLflow API → start a serving endpoint.**

```python
import mlflow
mlflow.set_registry_uri("databricks-uc")
with mlflow.start_run():
    info = mlflow.pyfunc.log_model(
        artifact_path="chain",
        python_model=my_chain,
        registered_model_name="genai.gold.my_rag_chain",   # UC 3-level name
        resources=[...],                                   # Q103 — required!
    )
```

Wrong paths:
- Pickle + upload to Volume + register (Q36 A) — indirect, error-prone.
- Docker image + serve (Q36 C) — Databricks does it for you.
- Flask + Gunicorn (Q36 D) — not a managed path.

---

## `resources=[...]` is required (Q103 ✅)

When your chain depends on a **Vector Search index** or another **serving endpoint** for embeddings, you MUST declare them as `resources` at log time — otherwise the deployed model can't call them (auth isn't passed through).

```python
from mlflow.models import resources as mr
resources = [
    mr.DatabricksVectorSearchIndex(index_name="genai.silver.doc_chunks_index"),
    mr.DatabricksServingEndpoint(endpoint_name="databricks-dbrx-instruct"),
    mr.DatabricksServingEndpoint(endpoint_name="databricks-gte-large-en"),
]
```

Q103 traps:
- "PyFunc auto-detects resources" — **false**.
- "Resources can't be logged with PyFunc" — **false**.
- "Fix in `artifact_path`" — wrong field.

---

## Endpoint type decision

| Volume / Need | Endpoint |
|---|---|
| Low request volume, not worth reserving capacity | **Pay-per-token (PPT)** (Q37 B ✅) |
| High volume, need SLAs, stable performance | **Provisioned Throughput (PT)** (Q75 D ✅) |
| Calling a 3rd-party model (OpenAI/Anthropic) from Databricks | **External Models** + rate limit (Q105) |

Q37 scenario: built on PT, not enough volume to justify PT → switch to PPT (cheaper idle cost).
Q75 scenario: built on PPT, volume is growing → switch to PT (SLAs + cost predictability).

### Rate limiting (Q73, Q105)

- **Q73**: prototyper accidentally ran thousands of inference queries → configure **rate limiting on the Foundation Model endpoints** (not prompt-engineering a refusal, not PyFunc throttle, not code review policy).
- **Q105**: External Models endpoint → define a QPM rate limit per user/group. Not "turn off nights" (Q105 D — production breakage), not "monthly budget" (Q105 C — blunt & disruptive).

---

## Pass secrets the right way (Q25)

> **Add credentials using environment variables** referencing Databricks Secrets.

```python
# At endpoint creation time:
config.served_entities[0].env_vars = {"OPENAI_API_KEY": "{{secrets/my_scope/openai_key}}"}
```

Wrong answers:
- `spark.conf.set()` — not available on serving endpoints (Q25 A)
- Feature Store API for secrets — wrong tool (Q25 B)
- Plain text — obvious leak (Q25 D)

---

## Cross-workspace model sharing (Q66)

> **Log directly into Unity Catalog; enable READ access in the dev workspace.**

Not: external registry, duplicate training pipeline, or export/import script.

---

## `ai_query()` for batch inference (Q101, Q110)

SQL function that calls a serving endpoint on every row of a query. Ideal for offline workflows.

```sql
SELECT ticket_id,
       ai_query(
         'my-pt-endpoint',
         'Extract subject, time-to-resolution, assigned engineer from: ' || ticket_text
       ) AS extracted
FROM genai.bronze.tickets
```

Exam-correct choices:
- **Q101**: 1M tickets × ~250 tokens each → `ai_query()` calling a **Provisioned Throughput endpoint** is most cost/time effective (scale + predictability).
- **Q110**: couple hundred rows/day → `ai_query()` with a **Pay-per-token endpoint**. No need for PT at that volume.

Wrong answers recurring in Q101/Q110:
- Custom GPU model serving (Q101 C) — over-engineered.
- `8xA10` local load (Q101 D) — reinventing serving.
- Download model + run locally in a job (Q110 C) — cold start + local inference = slow and unreliable.
- Call OpenAI batch API (Q110 D) — extra 3rd-party contract for no reason.

---

## SDK / API routing gotcha (Q89)

Querying Foundation Model endpoints from a notebook:

| Client | Auto-uses current session credentials? |
|---|---|
| `OpenAI` client (pointed at Databricks endpoint) | ✅ |
| `REST API via requests` library | ❌ — you must add the Authorization header yourself |
| `MLflow Deployments SDK` | ✅ |
| `Databricks Python SDK` | ✅ |

**Q89 answer: B — `requests` is the odd one out.**

---

## Authentication (Q58)

> **Use an access token belonging to a service principal.**

Not: OAuth M2M alone (too coarse-grained), not a workspace user's token (rotates on leave), not a frequently-rotated PAT shared between users (audit nightmare).

---

## Deliverables

1. `01_log_and_register_chain.py` — log PyFunc chain with `resources=[...]`, register to UC, deploy endpoint
2. `02_endpoint_type_decision.py` — create PPT + PT endpoints side by side, add a rate limit
3. `03_ai_query_batch.py` — SQL `ai_query()` over a Delta table
4. `04_secrets_and_auth.py` — configure endpoint env vars from Databricks Secrets; service principal auth pattern
