# Module 04 — Prompt Engineering & LLM Selection

## Why this module exists
The exam tests two inseparable skills: **write a prompt that makes the LLM do the right thing**, and **pick the LLM that can actually do the task at all**. Dozens of wrong answers come from trying to solve a prompt problem by swapping models, or a model problem by tweaking prompts.

---

## Prompt engineering patterns the exam drills

### 1. Structured-output extraction (Q16, Q18, Q50, Q61)
Correct pattern: **describe the input shape, describe the output shape, show a JSON example**.

```
You will be given a customer call transcript where the customer asks about product availability.
The outputs are either "In Stock" or "Out of Stock".
Format the output in JSON, for example: {"call_id":"123","label":"In Stock"}
```

Why this wins over distractors:
- "Respond with 'In Stock' if the customer asks for a product" (Q16 A) — tells the LLM to respond in the wrong mode (to the customer).
- No example, no labels list — the LLM hallucinates format.
- Human-readable format — downstream parsing breaks.

**Include a concrete JSON example with all fields** (Q18 B ✅, Q61 C ✅). Abstract instructions without an example underperform.

### 2. Few-shot for format control (Q14, Q63)
When output includes unwanted reasoning/explanation, give the LLM **2–4 input→output examples** of the exact format you want. Few-shot beats system-prompt instruction for format compliance.

Wrong alternatives:
- Truncating at newline (Q14 A) — brittle post-hoc hack.
- Tuning chunk size (Q14 B) — wrong layer of the stack.
- Zero-shot CoT (Q63 C) — adds *more* reasoning, opposite of what you want.

### 3. System prompt scope limiter (Q23, Q30, Q33, Q70)
For insurance-bot off-topic drift (Q23): respond with the canned message. This is a **Safety Guardrail** of type "Contextual" → the Mosaic AI Gateway literal term is "Safety Guardrail" (Q23 A).

For SnoPen off-topic (Q33): `"Include in the system prompt that the application is not supposed to answer any questions unrelated to SnoPen AI"` — not try to filter via retrieval alone.

### 4. Healthcare routing (Q30)
Severe/urgent symptoms → *"Please call your local emergency services."* Do not ask follow-up questions for acute presentations.

### 5. Chain-of-Thought vs ReAct vs DSPy (Q54, Q88, Q96)
- **CoT**: single-pass reasoning, no tool use → wrong for Q54 (needs external tools).
- **ReAct**: thought + action + observation loop → correct for Q54.
- **DSPy**: declarative, adaptive prompting without a static template → Q96 correct for dynamic personalization.
- **LangGraph + ReAct**: the orchestration shape for Q88 — define tools → define agent → init with ReAct+LLM+tools.

---

## LLM selection cheat sheet

| Scenario | Pick | Q# |
|---|---|---|
| Code generation (multiple languages, quality is the goal) | **CodeLlama-34B-Instruct-hf** | Q42, Q53 |
| Speech-to-text, speed critical | **Whisper-large-v3 (1.6B)** | Q46 |
| Long context OSS, quality open model | **DBRX** | Q45 |
| Confidential regulated data, best quality, no 3rd-party | **Llama2-70B** (self-hosted) | Q17 |
| Cost-conscious startup, domain-specific | smaller domain-specific OSS | Q9 |
| General code evaluation | **Big Code Models Leaderboard** + param count | Q83 |
| Select a medical model | check training data description for medical coverage | Q69 |

Wrong answers the exam repeats:
- **OpenAI GPT-4** for regulated confidential workloads → third-party transmission forbidden (Q17).
- **BGE-large** for code generation → that's an embedding model, not an LLM (Q42 B).
- **Dolly 1.5B** for best-quality answers → too small (Q17 A).
- **Pick most recent** or **most downloaded** on HF alone → weak signal (Q69 B, C).

---

## Pre/post processing prompts via MLflow PyFunc (Q27)

When you need custom Python to run *before* the prompt hits the LLM (redact PII, inject context, rewrite), the exam-correct approach is **wrap the chain in an MLflow PyFunc model** with a `predict()` that does preprocessing first. Don't:
- Modify "the LLM's internal architecture" — nonsensical (Q27 A).
- Only postprocess — reactive, not preventive (Q27 C).
- Skip preprocessing entirely (Q27 B — strictly wrong).

---

## Foundation Model API endpoints to know

| Endpoint | When to use | Pricing |
|---|---|---|
| `databricks-dbrx-instruct` | General chat, long context | PPT |
| `databricks-llama-2-70b-chat` | General chat | PPT |
| `databricks-meta-llama-3-*-instruct` | General chat, newer | PPT |
| `databricks-gte-large-en`, `databricks-bge-large-en` | Embeddings | PPT |
| `databricks-whisper-large-v3` | Speech-to-text | PPT |
| `databricks-llama-guard` | Output safety classification (Module 10) | PPT |

Pay-per-token (PPT) endpoints are **shared** across the workspace — cheap and instant to use, no SLA.

---

## Deliverables

1. `01_prompt_patterns.py` — structured output, few-shot, CoT examples with actual FM API calls
2. `02_model_selection_comparison.py` — call 3 endpoints on the same prompts, compare outputs and cost signals
3. `03_pyfunc_preprocess.py` — MLflow PyFunc that preprocesses prompts (Q27)
