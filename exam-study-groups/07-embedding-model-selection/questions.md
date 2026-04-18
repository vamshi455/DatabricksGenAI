# Group 07 — Embedding Model Selection

**Paradigm:** Match embedding model to **task constraints** (cost / latency / context length) and to **domain / modality**. MTEB leaderboard rank alone does not beat a domain-trained embedding.

```mermaid
flowchart TD
    Q[Question about<br/>embedding selection]
    Q --> C1{Cost / latency<br/>more important than quality?}
    C1 -->|Yes| SMALL[Smallest model,<br/>shortest context,<br/>smallest dim]
    C1 -->|No| Q2{Domain-specific text?<br/>legal, medical, code}
    Q2 -->|Yes| DOM[Embedding trained on<br/>related domain knowledge]
    Q2 -->|No| Q3{Multimodal?<br/>PDFs with diagrams}
    Q3 -->|Option 1: caption + text-only embed| CAP[Simpler, standard pipeline<br/>but loses diagram nuance]
    Q3 -->|Option 2: CLIP multimodal embed| CLIP[Flexible in query modality<br/>but more expensive infra]
    Q3 -->|No| LEAD[Can start from MTEB leaderboard<br/>but validate on your data]
```

**Trap:** "most recent / most downloaded / highest MTEB" alone are wrong when a domain-trained model exists.

---

## Question: 8
A Generative AI Engineer is creating an LLM-based application. The documents for its retriever have been chunked to a maximum of 512 tokens each. The Generative AI Engineer knows that cost and latency are more important than quality for this application. They have several context length levels to choose from.
Which will fulfill their need?

A. context length 514; smallest model is 0.44GB and embedding dimension 768

B. context length 2048: smallest model is 11GB and embedding dimension 2560

C. context length 32768: smallest model is 14GB and embedding dimension 4096

D. context length 512: smallest model is 0.13GB and embedding dimension 384

**Answer: D**

---

## Question: 65
A Generative AI Engineer is developing a RAG application and would like to experiment with different embedding models to improve the application performance.

Which strategy for picking an embedding model should they choose?

A. Pick an embedding model with multilingual support to support potential multilingual user questions

B. Pick the most recent and most performant open LLM released at the time

C. Pick an embedding model trained on related domain knowledge

D. Pick the embedding model ranked highest on the Massive Text Embedding Benchmark (MTEB) leaderboard hosted by HuggingFace

**Answer: C**

---

## Question: 98
A Generative AI Engineer has been asked to create an AI system that can answer questions of a company's PDF knowledge base, but many of the PDFs have diagrams in them. The engineer is considering two approaches:
- Using an image captioning model to generate text descriptions of diagrams and embedding those alongside the text components of the PDFs
- Using a multimodal model like CLIP to embed the diagrams and text components of the PDFs to a shared vector space

The engineer needs to evaluate the tradeoffs of these two model options to choose their approach.
Which statement correctly reflects the tradeoffs?

A. Option 1 is simpler due to use of standard text pipelines, but is strictly reliant on the caption accuracy Option 2 is more flexible in query modality, but can be more expensive due to infrastructure requirements

B. Option 1 is natively supported via Delta Sync API, but the accuracy will be harder to maintain due to multiple embeddings Option 2 is simpler to maintain due to unified embedding model, but isn't natively supported by Delta Sync API

C. Option 1 is more accurate due to the strength of text embedding models, but the multi-step embedding process isn't natively supported by Delta Sync API Option 2 has a singular embedding model and is therefore natively supported by Delta Sync API, but multimodal embedding models are weaker for retrieval

D. Option 1 is higher quality due to the relative performance of text-only embedding models, but is more expensive due to the multiple embedding models Option 2 is cheaper due to the single embedding model, but won't perform as well in multimodal settings because of the limited visual information Embedded

**Answer: A**
