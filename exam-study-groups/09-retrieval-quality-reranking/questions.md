# Group 09 — Retrieval Quality: Wrong-Retrieval, Reranking, Hybrid

**Paradigm:** When RAG returns the *wrong* document, fix **retrieval first** — *not* the LLM. Order of cheap → expensive fixes: metadata filter → better embedding / domain-tune embedding → hybrid search → rerank → (last resort) chunk & prompt changes. **Never** fine-tune the response-generating LLM to fix retrieval.

```mermaid
flowchart TD
    SYM[Symptom: RAG returns<br/>irrelevant / wrong-product docs]
    SYM --> S1[1. Use a different semantic<br/>similarity / embedding model]
    S1 --> S2[2. Add metadata filters<br/>building id, product id]
    S2 --> S3[3. Hybrid search<br/>BM25 + vector]
    S3 --> S4[4. Reranker over top-K<br/>reorders by relevance score]
    S4 --> S5[5. Fine-tune embedding<br/>on domain data]
    S5 -.never.-> LLM[X Fine-tune response LLM]
    style LLM fill:#f8d7da

    RANK[Reranker: top-5 retrieved,<br/>lower-ranked sometimes has<br/>higher context-relevancy]
    RANK --> USE[Use a reranker to reorder<br/>by relevance score<br/>before sending to LLM]
```

---

## Question: 22
Generative AI Engineer at an electronics company just deployed a RAG application for customers to ask questions about products that the company carries. However, they received feedback that the RAG response often returns information about an irrelevant product.
What can the engineer do to improve the relevance of the RAG's response?

A. Assess the quality of the retrieved context

B. Implement caching for frequently asked questions

C. Use a different LLM to improve the generated response

D. Use a different semantic similarity search algorithm

**Answer: D**

---

## Question: 91
A team uses Mosaic AI Vector Search to retrieve documents for their Retrieval-Augmented Generation (RAG) pipeline. The search query returns five relevant documents, and the first three are added to the prompt as context. Performance evaluation with Agent Evaluation shows that some lower-ranked retrieved documents have higher context relevancy scores than higher-ranked documents.

Which option should the team consider to optimize this workflow?

A. Use a reranker to order the documents based on the relevance scores.

B. Modify the prompt to instruct the LLM to order the documents based on the relevance scores.

C. Use a different embedding model for computing document embeddings.

D. Increase the number of documents added to the prompt to improve context relevance.

**Answer: A**

---

## Question: 94
A Generative AI Engineer is working on a RAG application for an architecture firm that has many similarly structured building plan documents. They find that architects are asking questions about a specific building, but the system is currently providing responses about the wrong buildings. They have a list of approaches that may resolve the issue but have limited time and must immediately discard any that will not be effective.
Which approach do they discard?

A. Fine tune the response generating LLM on thousands of similar documents

B. Increase number of retrieved documents and add a reranker

C. Use hybrid search to include building metadata like site name

D. Fine tune the embedding model on thousands of similar documents

**Answer: A**
