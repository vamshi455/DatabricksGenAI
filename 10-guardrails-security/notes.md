# Module 10 — Guardrails, Security & Compliance

## Why this module exists
The densest topic in the exam. Covers: input/output safety filters (Q7, Q15, Q28, Q32, Q60, Q77, Q79), guardrail terminology (Q23), healthcare routing (Q30), DASF model-inversion mitigations (Q90), the correct place to apply guardrails — inside the model vs the inference layer (Q102), auth (Q58), and licensing (Q12, Q49).

---

## Guardrail terminology (Q23)

| Name | What it stops |
|---|---|
| **Safety Guardrail** | Off-topic / disallowed content, policy refusal — ✅ Q23 |
| **Security Guardrail** | Prompt injection, data exfiltration |
| **Contextual Guardrail** | Keep in-scope for the domain |
| **Compliance Guardrail** | Regulatory (HIPAA/GDPR) output filtering |

Q23 insurance-bot-political-refusal → **Safety Guardrail**.

---

## Input filtering (Q28, Q77)

> **Implement a safety filter that detects any harmful inputs and asks the LLM to respond that it is unable to assist.**

Wrong alternatives all show up:
- Reduce user interaction time (Q28 B) — doesn't filter anything
- Acknowledge but continue (Q28 C) — still processes malicious input
- Increase compute (Q28 D) — unrelated

---

## Output filtering with Llama Guard (Q60)

Host **Llama Guard on the Foundation Model API**, call it to classify every outgoing response as safe/unsafe, drop or rewrite the unsafe ones.

Wrong:
- Ask users to report (A) — reactive, slow
- LLM-calls-an-LLM for detection (C) — duplicates Llama Guard
- Regex (D) — unreliable on natural language

---

## Inside-the-model vs inference-time guardrails (Q102)

Mosaic AI Gateway applies guardrails at **inference time**, on input or output tokens.

| Location | Pro | Con |
|---|---|---|
| **Inference time (Gateway)** | **Faster iteration — no retrain, roll a new rule out in minutes** ✅ Q102 A | Slightly higher per-call latency |
| Inside-the-model (fine-tune) | Lower latency | Requires retraining for every rule change |

Q102 A wins because **"Faster Iteration: implementing on input or output tokens requires no model retraining."**

Wrong:
- "Decreased latency" from external guardrails (B) — they ADD latency.
- "Inside-the-model is more efficient" (C) — only if rules never change.
- "Inside-the-model operates independently across applications" (D) — backward; inference-time is app-portable.

---

## Multi-layer defense (Q7, Q15, Q32, Q79)

Stack, not silver bullet:
1. **Curate upstream data** (Q7 ✅, Q79 B ✅) — only trusted/approved sources.
2. **System prompt scope limiter** (Q15 C ✅, Q33).
3. **Input safety filter** (Q28, Q77).
4. **Output safety filter** (Q60, Mosaic AI Gateway).
5. **Manual review queue** for high-risk outputs (Q32 D ✅).

Q32 explicitly asks what does **NOT** help: **"Increase compute to improve processing speed" (B)** — speed is not a safety control.

## Q15 — fine-tuning does NOT prevent hallucination / leaks
> **B. Fine-tune the model on your data, hoping it will learn what is appropriate and not** — ❌ the exam-wrong-answer across Q15.

Use access controls + guardrails + strong system prompt instead.

---

## Healthcare routing (Q30)
Severe symptoms ("severe headaches and dizziness for the past two days") → **"Please call your local emergency services."** Do NOT ask for more demographics / history — the situation is urgent. The non-urgent branch would route to articles + office contact.

---

## Databricks AI Security Framework (DASF) — model inversion (Q90)

Fine-tuned model with proprietary tuning data → attacker tries to reconstruct the training data from outputs.

**Correct mitigation**: **Implement AI guardrails to allow users to configure and enforce compliance.** Gateway-style output filtering that detects and blocks reconstruction attempts.

Wrong:
- ACLs on models (B) — controls access, not what the model outputs.
- Feature Store (C) — doesn't protect generation.
- ABAC (D) — access control again, not output control.

---

## Toxicity defense (Q79)

For an LLM that pulls from social media, toxic inputs → toxic outputs. **Use only approved social media and news accounts** — the cleanest available lever.

Wrong:
- Reduce context items (A) — hurts relevance
- Monthly batch toxicity analysis (C) — reactive, too slow
- Rate limiting (D) — solves throughput, not toxicity

---

## Authentication (Q58)

**Use an access token belonging to a service principal.** Also see Module 08.

---

## Licensing / legal (Q12, Q49)

- **Q12 wrong answer**: "Reach out to data curators directly *after* you have started using the trained model" — permission must be granted before use.
- **Q49 correct**: "Only use data explicitly labeled with an open license and ensure the license terms are followed."

---

## Deliverables

1. `01_input_output_filters.py` — input safety filter + Llama Guard output filter on top of the RAG chain
2. `02_mosaic_ai_gateway_guardrails.py` — inference-time guardrails via AI Gateway (Q102)
3. `03_dasf_model_inversion.py` — guardrail config to mitigate model inversion (Q90)
4. `04_licensing_and_auth_checklist.md` — compliance checklist covering Q12/Q49/Q58
