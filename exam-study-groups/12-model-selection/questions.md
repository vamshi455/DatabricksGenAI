# Group 12 — LLM / Foundation Model Selection

**Paradigm:** Match model to **task × constraints**. Build a decision grid:

```mermaid
flowchart TD
    Q[Task + constraints] --> T{Task modality?}
    T -->|Speech-to-text| WHIS[whisper-large-v3]
    T -->|Code generation| CODE[CodeLlama-34B-Instruct<br/>or CodeLlama-34b-Instruct-hf]
    T -->|Medical / domain-specific| DOM[Model whose card mentions<br/>training on that domain]
    T -->|Large context window open-source| LARGE[DBRX<br/>or Llama2-70B]
    T -->|Confidential / self-hosted| OPEN[Open-weight model —<br/>Llama2-70B, not GPT-4]
    T -->|Cost-conscious RAG startup| SMALL[Smaller domain-specific LLM]

    HUG[Selecting from HuggingFace?]
    HUG --> CHECK[Check model card +<br/>training data description<br/>for domain fit]
    HUG -.NOT.-> RECENT[X most-recently-uploaded]
    HUG -.NOT.-> DOWN[X most-downloaded alone]
    HUG -.NOT.-> FAMILY[X 'Mistral is good for everything']

    FT[Selecting for fine-tune on code?]
    FT --> CRIT[Focus on:<br/>Big Code Models Leaderboard<br/>+ Number of model parameters]
```

---

## Question: 9
A small and cost-conscious startup in the cancer research field wants to build a RAG application using Foundation Model APIs.
Which strategy would allow the startup to build a good-quality RAG application while being cost-conscious and able to cater to customer needs?

A. Limit the number of relevant documents available for the RAG application to retrieve from

B. Pick a smaller LLM that is domain-specific

C. Limit the number of queries a customer can send per day

D. Use the largest LLM possible because that gives the best performance for any general queries

**Answer: B**

---

## Question: 17
A Generative AI Engineer is tasked with developing a RAG application that will help a small internal group of experts at their company answer specific questions, augmented by an internal knowledge base. They want the best possible quality in the answers, and neither latency nor throughput is a huge concern given that the user group is small and they're willing to wait for the best answer. The topics are sensitive in nature and the data is highly confidential and so, due to regulatory requirements, none of the information is allowed to be transmitted to third parties.
Which model meets all the Generative AI Engineer's needs in this situation?

A. Dolly 1.5B

B. OpenAI GPT-4

C. BGE-large

D. Llama2-70B

**Answer: D**

---

## Question: 42
A team wants to serve a code generation model as an assistant for their software developers. It should support multiple programming languages. Quality is the primary objective.
Which of the Databricks Foundation Model APIs, or models available in the Marketplace, would be the best fit?

A. Llama2-70b

B. BGE-large

C. MPT-7b

D. CodeLlama-34B

**Answer: D**

---

## Question: 45
A Generative AI Engineer is tasked with developing an application that is based on an open source large language model (LLM). They need a foundation LLM with a large context window.
Which model fits this need?

A. DistilBERT

B. MPT-30B

C. Llama2-70B

D. DBRX

**Answer: D**

---

## Question: 46
A Generative AI Engineer is building an LLM-based application that has an important transcription (speech-to-text) task. Speed is essential for the success of the application.

Which open Generative AI models should be used?

A. DBRX

B. MPT-30B-Instruct

C. Llama-2-70b-chat-hf

D. whisper-large-v3 (1.6B)

**Answer: D**

---

## Question: 53
A Generative AI Engineer is asked to build an LLM application that would excel at code generation. They need to select a model that has been specifically trained to generate code.

Which model would likely produce the best results out of the box?

A. CodeLlama-34b-Instruct-hf

B. Mixtral-8x7B-v0.1

C. Llama-2-70b-hf

D. mpt-7b-8k-instruct

**Answer: A**

---

## Question: 69
Generative AI Engineer needs to build an LLM application that can understand medical documents, including recently published ones. They want to select an open model available on HuggingFace's model hub.

Which step is most appropriate for selecting an LLM?

A. Pick any model in the Mistral family, as Mistral models are good with all types of use cases

B. Select a model based on the highest number of downloads, as this indicates popularity, reliability, and general suitability

C. Select a model that is most recently uploaded, as this indicates the model is the newest and highly likely to be the most performant

D. Check for the model and training data description to identify if the model is trained on any medical data.

**Answer: D**

---

## Question: 83
An AI developer team wants to fine tune an open-weight model to have exceptional performance on a code generation use case. They are trying to choose the best model to start with. They want to minimize model hosting costs, and are using Huggingface model cards and spaces to explore models.

Which TWO model attributes and metrics should the team focus on to make their selection? (Choose two.)

A. Big Code Models Leaderboard

B. Number of model parameters

C. MTEB Leaderboard

D. Chatbot Arena Leaderboard

E. Number of model downloads last month

**Answer: AB**
