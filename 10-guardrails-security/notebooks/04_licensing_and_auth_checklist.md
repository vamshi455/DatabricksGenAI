# 10.04 — Licensing, authentication & compliance checklist

A 1-page checklist you should run before shipping any GenAI app. Maps to Q12, Q49, Q58.

---

## Data licensing (Q12, Q49)

- [ ] Every training or RAG corpus has a **documented license** — either an explicit open license or an explicit consent from the data owner.
- [ ] If the source is "publicly available," I have confirmed that **public ≠ licensed** (Q12 C's distractor).
- [ ] I reached out to data curators **before** using the trained model (Q12 correctly rejects the "after" option).
- [ ] If any data was created by me personally and is "completely original," the license I choose is recorded (Q49 B).
- [ ] Retention / redistribution terms satisfied.

---

## Authentication (Q58)

- [ ] Production calls use a **service principal access token** — not a workspace user token.
- [ ] The service principal is scoped via UC grants to only the resources the app needs.
- [ ] Token rotation is automated (e.g., via a secret backend).
- [ ] No tokens hardcoded; all secrets are Databricks Secret scope references (`{{secrets/scope/key}}`).

## API client gotcha (Q89)

- [ ] If we use the **`requests` library** for REST calls to FM endpoints, we explicitly set the `Authorization` header. `requests` does **not** automatically inherit the notebook session's credentials.
- [ ] Other clients (OpenAI client pointed at DBX, MLflow Deployments SDK, Databricks Python SDK) inherit session credentials automatically.

---

## Guardrail layering (Modules 10 notes.md)

- [ ] System prompt scope limiter configured (Q33, Q70).
- [ ] Input safety filter (Llama Guard / AI Gateway).
- [ ] Output safety filter (Llama Guard / AI Gateway).
- [ ] PII redaction mode set on AI Gateway (BLOCK or MASK).
- [ ] Manual review queue for high-risk outputs where applicable (Q32).
- [ ] Upstream data curated / sources approved (Q7, Q79).

---

## Monitoring tie-in

- [ ] Inference Tables enabled (Q6/Q47/Q93).
- [ ] Alerts configured on latency, error rate, and (if relevant) diversity.
- [ ] Evaluation runs (Module 07) are automated on a cadence.
