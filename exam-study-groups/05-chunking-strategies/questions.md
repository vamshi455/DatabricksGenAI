# Group 05 — Chunking Strategies (Size, Overlap, Hierarchy)

**Paradigm:** Chunking is *the* lever for retrieval quality. Pick a strategy that matches **document structure** (headers → hierarchical), **temporal continuity** (legal → windowed-with-overlap), **or** throughput (large HTML → recursive tag-based).

```mermaid
flowchart TD
    DOC[Source document]
    DOC --> STRUCT{Has strong structure?}
    STRUCT -->|Sections/headers<br/>technical docs, policies| HIER[Hierarchical chunking<br/>+ section-header prefix]
    STRUCT -->|Time-ordered narrative<br/>legal case, log| WIN[Windowed summarization<br/>with overlap]
    STRUCT -->|HTML with mixed<br/>text + tables + reviews| TAG[Recursive tag-based<br/>semantic split<br/>separate pipelines for tables/text]
    STRUCT -->|None / flat| RCS[Recursive Character<br/>TextSplitter]
    HIER --> MET[Always evaluate with a metric<br/>NDCG / recall / LLM-as-judge]
    WIN --> MET
    TAG --> MET
    RCS --> MET

    CTX[Context window overflow?<br/>BAD_REQUEST token error]
    CTX --> FIX1[Decrease chunk size]
    CTX --> FIX2[Reduce retrieved records k]
```

**Trap:** Increasing chunk size helps retrieval of *structured* content missing context; more overlap does NOT fix fragmented critical context — use hierarchical.

---

## Question: 1
A Generative AI Engineer has created a RAG application to look up answers to questions about a series of fantasy novels that are being asked on the author's web forum. The fantasy novel texts are chunked and embedded into a vector store with metadata (page number, chapter number, book title), retrieved with the user's query, and provided to an LLM for response generation. The Generative AI Engineer used their intuition to pick the chunking strategy and associated configurations but now wants to more methodically choose the best values.
Which TWO strategies should the Generative AI Engineer take to optimize their chunking strategy and parameters? (Choose two.)

A. Change embedding models and compare performance.

B. Add a classifier for user queries that predicts which book will best contain the answer. Use this to filter retrieval.

C. Choose an appropriate evaluation metric (such as recall or NDCG) and experiment with changes in the chunking strategy, such as splitting chunks by paragraphs or chapters. Choose the strategy that gives the best performance metric.

D. Pass known questions and best answers to an LLM and instruct the LLM to provide the best token count. Use a summary statistic (mean, median, etc.) of the best token counts to choose chunk size.

E. Create an LLM-as-a-judge metric to evaluate how well previous questions are answered by the most appropriate chunk. Optimize the chunking parameters based upon the values of the metric.

**Answer: CE**

---

## Question: 31
After changing the response generating LLM in a RAG pipeline from GPT-4 to a model with a shorter context length that the company self-hosts, the Generative AI Engineer is getting the following error:

```
{"error_code": "BAD_REQUEST", "message": "Bad request: rpc error: code = InvalidArgument desc = prompt token count (4595) cannot exceed 4096…"}
```

What TWO solutions should the Generative AI Engineer implement without changing the response generating model? (Choose two.)

A. Use a smaller embedding model to generate embeddings

B. Reduce the maximum output tokens of the new model

C. Decrease the chunk size of embedded documents

D. Reduce the number of records retrieved from the vector database

E. Retrain the response generating model using ALiBi

**Answer: CD**

---

## Question: 59
A Generative AI Engineer is developing a RAG system for their company to perform internal document Q&A for structured HR policies, but the answers returned are frequently incomplete and unstructured. It seems that the retriever is not returning all relevant context. The Generative AI Engineer has experimented with different embedding and response generating LLMs but that did not improve results.

Which TWO options could be used to improve the response quality? (Choose two.)

A. Add the section header as a prefix to chunks

B. Split the document by sentence

C. Use a larger embedding model

D. Increase the document chunk size

E. Fine tune the response generation model

**Answer: AD**

---

## Question: 85
A Generative AI Engineer at a legal firm is designing a RAG system to analyze historical legal case precedents. The system needs to process millions of court opinions and legal documents, already organized by time and topic, to track how interpretations of specific laws have evolved over time. All of these documents are in plain-text. The engineer needs to choose a chunking method that would most effectively preserve continuity and the temporal nature of the cases.

Which method do they choose?

A. Implement windowed summarization with overlapping chunks.

B. Implement a hierarchical tree structure, like RAPTOR, to group similar legal concepts.

C. Implement paragraph level embeddings with each chunk.

D. Implement sentence level embeddings with each chunk tagged with the time to enable metadata filtering.

**Answer: A**

---

## Question: 95
A Generative AI Engineer has deployed a RAG application that processes technical documentation - including API specs, troubleshooting guides, and product manuals - for a customer support system. The application currently uses uniform chunks of 512 tokens with 50-token overlap. Users report receiving fragmented responses that miss critical context. They need to choose an approach that can address this issue while maintaining query response time.
Which approach do they choose?

A. Implement semantic chunking with windowed summarization.

B. Implement hierarchical chunking based on document headers.

C. Increase the fixed chunk size to 1024 tokens.

D. Add more overlap between existing fixed-size chunks.

**Answer: B**

---

## Question: 107
A Generative AI Engineer is developing a large-scale RAG application that requires processing millions of HTML documents from a company's website. The document contains product descriptions with nested sections, pricing tables, and user reviews. The system needs to:
- Support semantic search across product features
- Preserve price comparison tables
- Handle frequent document updates
- Process 100,000 documents per hour
- Maintain contextual relationships between product descriptions and reviews

They need to select a chunking strategy that would optimize both search relevance and processing speed.
Which strategy do they select?

A. Process the HTML using recursive tag-based chunking that splits on semantic elements, with separate embedding pipelines for tabular and textual content.

B. Convert HTML to structured JSON objects, chunk based on logical product sections, and maintain cross-references between related chunks using metadata.

C. Use a Recursive TextSplitter with max chunk size of 512 tokens.

D. Use an LLM to analyze and summarize each HTML section before chunking, storing both the summary and original content.

**Answer: A**
