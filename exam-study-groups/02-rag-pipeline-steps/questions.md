# Group 02 — RAG Pipeline Build & Deploy Step Ordering

**Paradigm:** Memorize the canonical RAG build order. Distractors put "User submits query" or "Evaluate" in the wrong position.

```mermaid
flowchart LR
    A[1. Ingest documents<br/>from a source] --> B[2. Index documents<br/>& save to Vector Search]
    B --> C[3. User submits query<br/>against an LLM]
    C --> D[4. LLM retrieves<br/>relevant documents]
    D --> E[5. LLM generates<br/>a response]
    E --> F[6. Evaluate model]
    F --> G[7. Deploy using<br/>Model Serving]
    style A fill:#d4edda
    style G fill:#cce5ff
```

**Memory hook:** `Ingest → Index → Query → Retrieve → Generate → Evaluate → Deploy`. For "least-cost, least-effort" QA on frequently-changing docs: just **prompt + retriever + LLM** (no fine-tune, no agent).

---

## Question: 2
A Generative AI Engineer is designing a RAG application for answering user questions on technical regulations as they learn a new sport.
What are the steps needed to build this RAG application and deploy it?

A. Ingest documents from a source -> Index the documents and saves to Vector Search -> User submits queries against an LLM -> LLM retrieves relevant documents -> Evaluate model -> LLM generates a response -> Deploy it using Model Serving

B. Ingest documents from a source -> Index the documents and save to Vector Search -> User submits queries against an LLM -> LLM retrieves relevant documents -> LLM generates a response -> Evaluate model -> Deploy it using Model Serving

C. Ingest documents from a source -> Index the documents and save to Vector Search -> Evaluate model -> Deploy it using Model Serving

D. User submits queries against an LLM -> Ingest documents from a source -> Index the documents and save to Vector Search -> LLM retrieves relevant documents -> LLM generates a response -> Evaluate model -> Deploy it using Model Serving

**Answer: B**

---

## Question: 19
A Generative AI Engineer has been asked to build an LLM-based question-answering application. The application should take into account new documents that are frequently published. The engineer wants to build this application with the least cost and least development effort and have it operate at the lowest cost possible.
Which combination of chaining components and configuration meets these requirements?

A. For the application a prompt, a retriever, and an LLM are required. The retriever output is inserted into the prompt which is given to the LLM to generate answers.

B. The LLM needs to be frequently with the new documents in order to provide most up-to-date answers.

C. For the question-answering application, prompt engineering and an LLM are required to generate answers.

D. For the application a prompt, an agent and a fine-tuned LLM are required. The agent is used by the LLM to retrieve relevant content that is inserted into the prompt which is given to the LLM to generate answers.

**Answer: A**

---

## Question: 41
A company has a typical RAG-enabled, customer-facing chatbot on its website.

![RAG flow diagram](diagram-q41.png)
> *Diagram in PDF:* `User Questions → 1. → 2. → 3. → 4. → Output`

Select the correct sequence of components a user's questions will go through before the final output is returned. Use the diagram above for reference.

A. 1. embedding model, 2. vector search, 3. context-augmented prompt, 4. response-generating LLM

B. 1. context-augmented prompt, 2. vector search, 3. embedding model, 4. response-generating LLM

C. 1. response-generating LLM, 2. vector search, 3. context-augmented prompt, 4. embedding model

D. 1. response-generating LLM, 2. context-augmented prompt, 3. vector search, 4. embedding model

**Answer: A**

---

## Question: 72
A Generative AI Engineer is building a RAG application for answering employee questions on company policies.

What are the steps needed to build this RAG application and deploy it?

A. Ingest documents from a source -> Index the documents and saves to Vector Search -> User submits queries against an LLM -> LLM retrieves relevant documents -> Evaluate model -> LLM generates a response -> Deploy it using Model Serving

B. User submits queries against an LLM -> Ingest documents from a source -> Index the documents and save to Vector Search -> LLM retrieves relevant documents -> LLM generates a response -> Evaluate model -> Deploy it using Model Serving

C. Ingest documents from a source -> Index the documents and save to Vector Search -> Evaluate model -> Deploy it using Model Serving -> User submits queries against an LLM -> LLM retrieves relevant documents -> LLM generates a response

D. Ingest documents from a source -> Index the documents and save to Vector Search -> User submits queries against an LLM -> LLM retrieves relevant documents -> LLM generates a response -> Evaluate model -> Deploy it using Model Serving

**Answer: D**
