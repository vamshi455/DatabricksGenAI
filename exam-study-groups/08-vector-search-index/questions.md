# Group 08 — Vector Search Index: Type, Filtering, ANN

**Paradigm:** Three decisions: **(a)** direct-access vs delta-sync, **(b)** managed vs self-managed embeddings, **(c)** which ANN evaluation metric. Semantic accuracy is measured with **cosine similarity**, not BLEU/ROUGE/Levenshtein.

```mermaid
flowchart TD
    EP[vsc.create_endpoint done]
    EP --> SRC{Source data in a Delta table?}
    SRC -->|Yes — want auto-sync| DSI[create_delta_sync_index]
    SRC -->|No — push docs manually| DAI[create_direct_access_index]
    DSI --> EMB{Embedding computed by...}
    EMB -->|Databricks managed model| MAN[managed embeddings]
    EMB -->|Your own endpoint| SELF[self-managed embeddings]

    Q[Need filtering on<br/>date / topic / tenant?]
    Q --> META[Include metadata columns<br/>on the index, filter at query time]

    ANN[Compare LSH vs HNSW<br/>for semantic accuracy?]
    ANN --> COS[Cosine similarity vs<br/>representative test inputs]
    BLEU[BLEU] -.not for retrieval.-> X1[X]
    ROUGE[ROUGE] -.not for retrieval.-> X2[X]
    LEV[Levenshtein] -.not for semantic.-> X3[X]
```

---

## Question: 24
A Generative AI Engineer I using the code below to test setting up a vector store:

```python
from databricks.vector_search.client import VectorSearchClient
vsc = VectorSearchClient()
vsc.create_endpoint(
    name= "vector_search_test",
    endpoint_type= "STANDARD"
)
```

Assuming they intend to use Databricks managed embeddings with the default embedding model, what should be the next logical function call?

A. vsc.get_index()

B. vsc.create_delta_sync_index()

C. vsc.create_direct_access_index()

D. vsc.similarity_search()

**Answer: B**

---

## Question: 48
A Generative AI Engineer is deciding between using LSH (Locality Sensitive Hashing) and HNSW (Hierarchical Navigable Small World) for indexing their vector database. Their top priority is semantic accuracy.

Which approach should the Generative AI Engineer use to evaluate these two techniques?

A. Compare the cosine similarities of the embeddings of returned results against those of a representative sample of test inputs

B. Compare the Bilingual Evaluation Understudy (BLEU) scores of returned results for a representative sample of test inputs

C. Compare the Recall-Oriented-Understudy for Gisting Evaluation (ROUGE) scores of returned results for a representative sample of test inputs

D. Compare the Levenshtein distances of returned results against a representative sample of test inputs

**Answer: A**

---

## Question: 74
A Generative AI Engineer is setting up a Databricks Vector Search that will lookup news articles by topic within 10 days of the date specified. An example query might be "Tell me about monster truck news around January 5th 1992". They want to do this with the least amount of effort.

How can they set up their Vector Search index to support this use case?

A. Create separate indexes by topic and add a classifier model to appropriately pick the best index.

B. Include metadata columns for article date and topic to support metadata filtering.

C. Pass the query directly to the vector search index and return the best articles.

D. Split articles by 10 day blocks and return the block closest to the query.

**Answer: B**

---

## Question: 97
A Generative AI Engineer is integrating Mosaic AI Vector Search into a Retrieval-Augmented Generation (RAG) system. The source data, comprising simple text entries, is stored in a Delta table. To simplify the workflow, the engineer plans to use an embedding model served via a Mosaic AI Model Serving endpoint to automatically compute embeddings during data synchronization from the Delta table to the vector search index.
Which method should the engineer use to achieve this integration?

A. Delta sync index with managed embeddings

B. Delta sync index with self-managed embeddings

C. Direct vector access index

D. Hybrid embedding computing

**Answer: A**
