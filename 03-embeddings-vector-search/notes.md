# Module 03 — Embeddings & Vector Search

## Why this module exists
The exam treats "pick the right embedding + the right index + the right filter" as three separate skills. Missing any one of them is the difference between a RAG app that answers correctly and one that returns irrelevant product info (Q22, Q94).

---

## Picking an embedding model

Correct ranking of signals (from Q65, Q69, Q83, Q84):

1. **Domain match** of training data — a medical-trained model beats a general-purpose leaderboard leader for medical docs (Q65 ✅, Q69 ✅).
2. **Task match** — code models for code (Q83 Big Code Leaderboard), text for text.
3. **Size vs cost** — number of parameters matters (Q83 B) because it determines hosting cost.
4. **MTEB leaderboard** — a signal, not the only signal. **Never pick purely on MTEB** (Q65 D wrong).
5. **Downloads / recency** are weak signals (Q69 B and C wrong).

Multilingual models are only needed if queries are multilingual. Otherwise domain match wins.

---

## Context length vs embedding dim tradeoff (Q8)

The chunks in the task are capped at 512 tokens. "Cost and latency are more important than quality." The correct pick:

| Option | Context | Size | Dim | Correct? |
|---|---|---|---|---|
| A | 514 | 0.44 GB | 768 | no — smaller exists |
| B | 2048 | 11 GB | 2560 | way oversized |
| C | 32768 | 14 GB | 4096 | absurd for 512 chunks |
| **D** | **512** | **0.13 GB** | **384** | **✅ matches chunk size, smallest** |

**Rule**: the embedding model's context length just needs to cover the chunk size. Bigger context is wasted money.

---

## Databricks Vector Search — 3 index types

| Index type | When | Key API call |
|---|---|---|
| **Delta Sync, managed embeddings** | Source Delta table has a text column; let VS compute embeddings automatically | `vsc.create_delta_sync_index(...)` with `embedding_source_column` (Q24 ✅, Q97 A) |
| **Delta Sync, self-managed embeddings** | You precompute embeddings via a Model Serving endpoint | `vsc.create_delta_sync_index(...)` with `embedding_vector_column` and `embedding_model_endpoint_name` (Q97 option B — but Q97 correctly picks A for "automatically compute on sync") |
| **Direct Access** | You insert records one at a time, no Delta backing table | `vsc.create_direct_access_index(...)` |

**After `create_endpoint(...)` with `endpoint_type="STANDARD"`**, using default managed embeddings, the next call is **`create_delta_sync_index()`** (Q24 ✅), never `similarity_search()` first.

---

## Common failure modes

| Symptom | Likely cause | Fix | Q# |
|---|---|---|---|
| `create_delta_sync_index` fails | CDF not enabled on source | `ALTER TABLE ... SET TBLPROPERTIES ('delta.enableChangeDataFeed'='true')` | Q104 |
| RAG returns wrong product's info | Retrieval grabs near-identical chunks from wrong doc | Hybrid search + metadata filter by product/building name | Q22, Q94 |
| Lower-ranked docs more relevant than top-ranked | Raw vector similarity ≠ task relevance | **Rerank** the top-K | Q91 |
| Date-bounded queries slow / wrong | No metadata column on date | Add date to the source table and use metadata filter | Q74 |

---

## Reranking (Q91)

Vector search returns `top_k` by cosine. A cross-encoder reranker (or LLM-as-reranker) then scores each of those K against the query jointly, reordering. Databricks' Agent Evaluation's `context_relevancy` score exposes the need: if lower-ranked docs score higher, you have a reranking problem.

**Wrong distractors**:
- "Change embedding model" (Q91 C) might help marginally but doesn't fix ordering mis-calibration.
- "Tell the LLM to reorder" (Q91 B) asks the LLM to do what the vector store should.

---

## LSH vs HNSW — how to evaluate (Q48)

When the priority is **semantic accuracy**, don't measure text-match metrics. Compare cosine similarity of each ANN algorithm's returned results against a representative test set (Q48 A ✅). BLEU/ROUGE/Levenshtein are for *text generation*, not retrieval quality.

---

## Metadata filtering (Q74)

Example: "Tell me about monster truck news around January 5th 1992, within 10 days."
- Create index with a date column in `pipeline_type` schema.
- Query with metadata filter: `filters={"date": {"$gte": "1991-12-26", "$lte": "1992-01-15"}}`.
- Wrong distractors: separate indexes per topic (Q74 A — explodes complexity), no filter (C), 10-day blocks (D — fragile).

---

## Multi-modal (Q98) — decision

| Option | When |
|---|---|
| **Caption diagrams → embed captions alongside text** (Option 1) | Simpler, native Delta Sync; caption quality is the ceiling |
| **CLIP unified embeddings** (Option 2) | Flexible modality queries; not natively Delta-Sync-friendly, more infra |

Q98 correct answer (A): captures that Option 1 is simpler but caption-accuracy-bound; Option 2 is more flexible but costlier.

---

## Deliverables

1. `01_embedding_model_comparison.py` — score embeddings against a held-out test set
2. `02_create_delta_sync_index.py` — the canonical endpoint + managed-embeddings index
3. `03_metadata_filtering.py` — filtering by date/section
4. `04_reranking_and_hybrid.py` — rerank top-K + a keyword/vector hybrid combo
