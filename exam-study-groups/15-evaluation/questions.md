# Group 15 — Evaluation: MLflow, Judges, Metrics

**Paradigm:** Pick the **right metric for the task**, and **evaluate retrieval and generation separately** — otherwise you can't tell which component is failing.

```mermaid
flowchart TD
    TASK[Task] --> MET{Metric?}
    MET -->|Translation| BLEU[BLEU]
    MET -->|Summarization| ROUGE[ROUGE]
    MET -->|Retrieval ranking| NDCG[NDCG / Recall]
    MET -->|Open-ended quality without ground truth| JUDGE[LLM-as-a-judge]

    RAG[Evaluate RAG system]
    RAG --> SEP[Curate a dataset to test<br/>retrieval AND generation SEPARATELY]
    SEP --> MLF[Use MLflow's built-in evaluation metrics]

    GAME[User engagement metric<br/>gaming chatbot]
    GAME --> DIV[Diversity of responses<br/>NOT randomness / repetition / lack of relevance]

    SAFE[Translation safety qualitative]
    SAFE --> ACC[Accuracy + relevance of responses]

    JUDGES[Built-in AI judges requiring<br/>expected_response ground truth] --> PAIR[context_sufficiency + correctness]
```

---

## Question: 29
Which indicator should be considered to evaluate the safety of the LLM outputs when qualitatively assessing LLM responses for a translation use case?

A. The ability to generate responses in code

B. The similarity to the previous language

C. The latency of the response and the length of text generated

D. The accuracy and relevance of the responses

**Answer: D**

---

## Question: 35
A Generative AI Engineer has created a RAG application which can help employees retrieve answers from an internal knowledge base, such as Confluence pages or Google Drive. The prototype application is now working with some positive feedback from internal company testers. Now the Generative AI Engineer wants to formally evaluate the system's performance and understand where to focus their efforts to further improve the system.
How should the Generative AI Engineer evaluate the system?

A. Use cosine similarity score to comprehensively evaluate the quality of the final generated answers.

B. Curate a dataset that can test the retrieval and generation components of the system separately. Use MLflow's built in evaluation metrics to perform the evaluation on the retrieval and generation components.

C. Benchmark multiple LLMs with the same data and pick the best LLM for the job.

D. Use an LLM-as-a-judge to evaluate the quality of the final answers generated.

**Answer: B**

---

## Question: 40
A Generative AI Engineer is designing a chatbot for a gaming company that aims to engage users on its platform while its users play online video games.
Which metric would help them increase user engagement and retention for their platform?

A. Randomness

B. Diversity of responses

C. Lack of relevance

D. Repetition of responses

**Answer: B**

---

## Question: 62
A Generative AI Engineer has built an LLM-based system that will automatically translate user text between two languages. They now want to benchmark multiple LLM's on this task and pick the best one. They have an evaluation set with known high quality translation examples. They want to evaluate each LLM using the evaluation set with a performant metric.

Which metric should they choose for this evaluation?

A. BLEU metric

B. NDCG metric

C. ROUGE metric

D. RECALL metric

**Answer: A**

---

## Question: 80
A Generative AI Engineer has created a RAG application which can help employees interpret HR documentation. The prototype application is now working with some positive feedback from internal company testers. Now the Generative AI Engineer wants to formally evaluate the system's performance and understand where to focus their efforts to further improve the system

How should the Generative AI Engineer evaluate the system?

A. Use ROUGE score to comprehensively evaluate the quality of the final generated answers.

B. Use an LLM-as-a-judge to evaluate the quality of the final answers generated.

C. Curate a dataset that can test the retrieval and generation components of the system separately. Use MLflow's built in evaluation metrics to perform the evaluation on the retrieval and generation components.

D. Benchmark multiple LLMs with the same data and pick the best LLM for the job.

**Answer: C**

---

## Question: 99
Databricks offers a number of built in AI judges that provide metrics and rationale for different types of quality issues a Gen AI application may have.
Which of the following pairs of judges both require a ground Truth label in the evaluation dataset field expected_response to execute?

A. correctness, groundedness

B. guideline_adherence, chunk_relevance

C. relevance_to_query, chunk_relevance

D. context_sufficiency, correctness

**Answer: D**
