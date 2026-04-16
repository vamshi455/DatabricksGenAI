# Module 07 — Evaluation

## Why this module exists
The exam's trickiest section. The right answer is almost always **"curate an eval set and use MLflow's built-in metrics separately on retrieval and generation"** (Q35, Q80). But you also need to know which specific judge requires ground truth and which metric belongs with which task.

---

## The golden rule (Q35, Q80)

> **Curate a dataset that can test retrieval and generation separately. Use MLflow's built-in evaluation metrics on each.**

Why it beats the distractors:
- Cosine similarity on final answers only (Q35 A, Q80 A as ROUGE): too coarse, can't localize the failure.
- LLM-as-a-judge on final answers only (Q35 D, Q80 B): valuable but skips retrieval.
- Benchmark multiple LLMs on the same data (Q35 C, Q80 D): model-picking, not system eval.

---

## Built-in Databricks Agent Evaluation judges (Q99)

| Judge | Requires ground-truth `expected_response`? |
|---|---|
| `correctness` | ✅ YES |
| `context_sufficiency` | ✅ YES |
| `groundedness` | ❌ no |
| `relevance_to_query` | ❌ no |
| `guideline_adherence` | ❌ no |
| `chunk_relevance` | ❌ no |

**Q99 correct answer (D)**: `context_sufficiency` + `correctness` both need `expected_response`.

Memory aid: the two judges with "*truth*-like" semantics (correctness = "is the answer right", context_sufficiency = "does the context *contain* the right answer") need the truth. The others are model-judgment calls.

---

## Task-specific metrics

| Task | Right metric | Q# |
|---|---|---|
| Translation quality | **BLEU** | Q62 |
| Retrieval quality | **NDCG** / recall | Q1 |
| Summarization quality | **ROUGE** | — |
| Chunk strategy optimization | **LLM-as-a-judge on how well previous questions are answered by the retrieved chunk** | Q1 |
| User-engagement goal (gaming chatbot) | **Diversity of responses** | Q40 |
| Safety on translation use case | **Accuracy and relevance of responses** | Q29 |

Wrong metrics the exam tests:
- **MMLU** for prod customer-service monitoring (Q67) — that's a base-model benchmark, not prod monitoring.
- **Energy usage per query** (Q3 B) — not a quality metric.
- **Final perplexity scores from training** (Q3 C) — training artifact, doesn't reflect prod.
- **HuggingFace leaderboard numbers** (Q3 D) — static, not about your data.
- **Latency** for safety (Q29 C) — speed ≠ safety.
- **Randomness** for engagement (Q40 A) — randomness ≠ diversity.

---

## Chunk-strategy optimization methodology (Q1)
Two correct strategies:
- **Evaluate with LLM-as-a-judge**: for each chunking configuration, have the LLM grade how well the retrieved chunks answer known questions. Optimize chunk size on the judge's score (Q1 E ✅).
- **Experiment with an evaluation metric (recall, NDCG)** and vary chunking (paragraph vs chapter) (Q1 C ✅).

Wrong:
- Swap embedding models (Q1 A) — changing the wrong variable.
- Classify which book to search (Q1 B) — a routing hack, not an evaluation.
- Ask LLM for the best token count (Q1 D) — LLMs don't know your retrieval metric.

---

## Evaluation vs monitoring phases (Q106)

> **Evaluation phase** uses an evaluation dataset + Mosaic AI Agent Evaluation to assess metrics/traces.
> **Monitoring phase** relies on **inference tables** as source data to build a metrics profile in prod.

The distinction matters: evaluation is offline on a curated set; monitoring is online on actual traffic.

---

## Deliverables

1. `01_build_eval_set.py` — write an eval Delta table at `genai.gold.eval_set` (`request`, `expected_response`, `expected_retrieved_context`)
2. `02_mlflow_evaluate_rag.py` — `mlflow.evaluate()` with `databricks-agent` metrics on the Module 05 chain
3. `03_judge_deep_dive.py` — run every built-in judge, show which break without `expected_response`
4. `04_task_specific_metrics.py` — BLEU for a translation chain, NDCG for a retrieval chain
