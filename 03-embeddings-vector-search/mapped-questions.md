# Module 03 — Mapped Practice Questions

| Q# | Drill | Proof |
|---|---|---|
| Q8  | Match embedding context to chunk size; pick smallest | notes.md table |
| Q22 | Improve retrieval relevance (wrong product info) | `04_reranking_and_hybrid.py` |
| Q24 | Next call after `create_endpoint` is `create_delta_sync_index` | `02_create_delta_sync_index.py` |
| Q48 | Eval ANN algos via cosine on test set, not BLEU/ROUGE | `04_reranking_and_hybrid.py` — "LSH vs HNSW" |
| Q65 | Pick embedding by domain, not MTEB alone | `01_embedding_model_comparison.py` |
| Q69 | Pick model whose training data matches task domain | notes.md |
| Q74 | Metadata columns for date/topic filter | `03_metadata_filtering.py` |
| Q83 | Code task → Big Code Leaderboard + param count | notes.md |
| Q84 | Discard "match chunk size to context window" | notes.md |
| Q91 | Add reranker when ordering is miscalibrated | `04_reranking_and_hybrid.py` |
| Q94 | Hybrid + metadata; discard response-LLM fine-tune | `04_reranking_and_hybrid.py` |
| Q97 | Delta Sync with managed embeddings when endpoint auto-computes | `02_create_delta_sync_index.py` |
| Q98 | Captioning vs CLIP tradeoffs | notes.md "Multi-modal" |
| Q104| CDF must be on for Delta Sync | Module 02 notebook 04 + notes.md |
