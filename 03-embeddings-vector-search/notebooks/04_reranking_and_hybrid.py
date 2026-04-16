# Databricks notebook source
# MAGIC %md
# MAGIC # 03.04 — Reranking + hybrid search
# MAGIC
# MAGIC - **Q91**: lower-ranked results are more relevant than top-ranked → add a **reranker** over the top-K.
# MAGIC - **Q94**: architecture firm retrieves wrong building's docs → **hybrid search** with building-name metadata is one of the valid fixes (discard: fine-tune the response LLM).

# COMMAND ----------

# MAGIC %pip install -q sentence-transformers>=3.0.0 databricks-vectorsearch>=0.40
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1 — vector retrieve top-K from the index

# COMMAND ----------

from databricks.vector_search.client import VectorSearchClient

ENDPOINT_NAME = "genai_vs_endpoint"
INDEX_NAME    = "genai.silver.doc_chunks_index"

vsc = VectorSearchClient()
idx = vsc.get_index(endpoint_name=ENDPOINT_NAME, index_name=INDEX_NAME)

query = "How many vacation days do employees get?"
top_k = idx.similarity_search(
    query_text=query,
    columns=["chunk_id","chunk_text"],
    num_results=20,
)
candidates = [{"chunk_id": r[0], "chunk_text": r[1], "vs_score": r[-1]}
              for r in top_k["result"]["data_array"]]
print(f"Retrieved {len(candidates)} candidates from vector search")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2 — rerank with a cross-encoder (Q91)
# MAGIC A cross-encoder scores `(query, doc)` jointly, fixing the mis-ordering that pure bi-encoder cosine can produce.

# COMMAND ----------

from sentence_transformers import CrossEncoder

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")
pairs = [(query, c["chunk_text"]) for c in candidates]
scores = reranker.predict(pairs)

for c, s in zip(candidates, scores):
    c["rerank_score"] = float(s)

candidates.sort(key=lambda c: c["rerank_score"], reverse=True)
for c in candidates[:5]:
    print(f"vs={c['vs_score']:.3f}  rerank={c['rerank_score']:.3f}  {c['chunk_text'][:80]}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3 — hybrid with metadata filter (Q94)
# MAGIC For the architecture scenario: filter by site name / building ID as metadata, then vector search within the filtered set, then rerank.

# COMMAND ----------

# Example filter pattern you'd use in a real building-docs index:
# res = idx.similarity_search(
#     query_text=query,
#     filters={"building_id": "BLDG-42"},     # <-- the metadata disambiguation
#     num_results=20,
# )
# candidates = rerank(res)
#
# Distractors discarded in Q94:
#   A — Fine-tune the response LLM  (doesn't fix retrieval)
#   B — Increase N and add a reranker  (valid, keep)
#   C — Hybrid with metadata          (valid, keep)
#   D — Fine-tune embedding model     (valid but expensive, keep as last resort)

# COMMAND ----------

# MAGIC %md
# MAGIC ## LSH vs HNSW eval (Q48)
# MAGIC When benchmarking two ANN algorithms for **semantic accuracy**, use cosine similarity on a held-out test set — not BLEU/ROUGE/Levenshtein (those measure text generation).
# MAGIC
# MAGIC Sketch:
# MAGIC ```python
# MAGIC for algo in ["LSH","HNSW"]:
# MAGIC     retrieved = build_index(algo).search(test_queries)
# MAGIC     avg_sim = mean(cosine(retrieved_vec, gold_vec) for each q)
# MAGIC     print(algo, avg_sim)
# MAGIC ```
