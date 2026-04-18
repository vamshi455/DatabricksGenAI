# Group 17 — Production Monitoring: Inference Tables, MLflow Tracing, Metrics

**Paradigm:** On Databricks you do **not** write a microservice to log requests — turn on **Inference Tables** and visualize via Lakeview. For agent debugging use **MLflow tracing**. **Operational** metrics are captured by default; **quality** metrics need your own eval.

```mermaid
flowchart TD
    WANT[Want to log requests<br/>+ responses from endpoint] --> IT[Enable Inference Tables<br/>on Serving endpoint]
    IT --> DASH[Build Lakeview dashboard<br/>on the inference table]

    DBG[Agent fails at one step,<br/>hard to debug] --> TRACE[MLflow tracing — visibility<br/>into each step's behavior]

    WHAT[What metrics are auto-captured<br/>by Mosaic AI Agent Framework?] --> OP[ONLY operational:<br/>request volume, latency, errors]
    OP -.not automatic.-> QUAL[X quality metrics<br/>correctness, guideline adherence]

    METRIC[Which metric for<br/>a production LLM app?] --> GOOD[Factual accuracy, latency,<br/>request throughput]
    METRIC -.NOT.-> BAD[X MMLU score — that's an<br/>offline foundation-model benchmark]
    METRIC -.NOT.-> BAD2[X Energy per query,<br/>HF leaderboard, training perplexity]

    LC[Lifecycle phases] --> EVAL[Evaluation phase:<br/>uses MLflow Agent Evaluation +<br/>an eval dataset → metrics + traces]
    LC --> MON[Monitoring phase:<br/>metrics built on Inference Tables]
```

---

## Question: 3
A Generative AI Engineer just deployed an LLM application at a digital marketing company that assists with answering customer service inquiries.
Which metric should they monitor for their customer service LLM application in production?

A. Number of customer inquiries processed per unit of time

B. Energy usage per query

C. Final perplexity scores for the training of the model

D. HuggingFace Leaderboard values for the base LLM

**Answer: A**

---

## Question: 6
A Generative AI Engineer has a provisioned throughput model serving endpoint as part of a RAG application and would like to monitor the serving endpoint's incoming requests and outgoing responses. The current approach is to include a micro-service in between the endpoint and the user interface to write logs to a remote server.
Which Databricks feature should they use instead which will perform the same task?

A. Vector Search

B. Lakeview

C. DBSQL

D. Inference Tables

**Answer: D**

---

## Question: 47
A Generative AI Engineer has a provisioned throughput model serving endpoint as part of a RAG application and would like to monitor the serving endpoint's incoming requests and outgoing responses.

Which Databricks feature should they use?

A. AutoML

B. Vector Search

C. Inference Tables

D. Feature Serving

**Answer: C**

---

## Question: 67
A Generative AI Engineer has just deployed an LLM application at a manufacturing company that assists with answering customer service inquiries. They need to identify the key enterprise metrics to monitor the application in production.

Which is NOT a metric they will implement for their customer service LLM application in production?

A. Massive Multi-task Language Understanding (MMLU) score

B. Number of customer inquiries processed per unit of time

C. Factual accuracy of the response

D. Time taken for LLM to generate a response

**Answer: A**

---

## Question: 86
A Generative AI Engineer is developing an agent system using a popular agent-authoring library. The agent comprises multiple parallel and sequential chains. The engineer encounters challenges as the agent fails at one of the steps, making it difficult to debug the root cause. They need to find an appropriate approach to research this issue and discover the cause of failure.

Which approach do they choose?

A. Enable MLflow tracing to gain visibility into each agent's behavior and execution step.

B. Run MLflow.evaluate to determine root cause of failed step.

C. Implement structured logging within the agent's code to capture detailed execution information.

D. Deconstruct the agent into independent steps to simplify debugging.

**Answer: A**

---

## Question: 92
A generative AI engineer is deploying an AI agent authored with MLflow's ChatAgent interface for a retail company's customer support system on Databricks. The agent must handle thousands of inquiries daily, and the engineer needs to track its performance and quality in real-time to ensure it meets service-level agreements.

Which metrics are automatically captured by default and made available for monitoring when the agent is deployed using the Mosaic AI Agent Framework?

A. Operational metrics like request volume, latency, and errors

B. Quality metrics like correctness and guideline adherence

C. Both operational and quality metrics

D. No metrics are automatically captured

**Answer: A**

---

## Question: 93
A Generative AI Engineer is developing an internal Retrieval-Augmented Generation (RAG) chatbot for the support team to query product documentation. The engineer recognizes the need for continuous monitoring of response quality once the system is in production. This quality monitoring will involve analyzing response text, model inputs, and the parameters used to generate responses.
Which approach would most effectively enable the engineer to monitor the chatbot's quality?

A. Enable inference tables and display key metrics from the logged request/response pairs in a dashboard.

B. Implement logging of request/response pairs within the model and ingest the logs from stdout into a table that can be visualized in a dashboard.

C. Develop a proxy service that logs requests to the model endpoint and displays this data in a dashboard.

D. Regularly survey users about their experience with the chatbot to assess its quality.

**Answer: A**

---

## Question: 106
Which of the following statements accurately identifies differences between the evaluation phase and the monitoring phase in the generative AI application lifecycle within Databricks?

A. The evaluation phase uses all inference history to assess agent performance and readiness for production, while in the monitoring phase uses only new inference table records to monitor performance.

B. The evaluation phase uses Mosaic AI Agent Evaluation and an evaluation dataset to assess an agent's performance metrics and traces, while the monitoring phase relies on inference tables as source data for creating a metrics profile.

C. The evaluation phase ensures the agent's responses comply with business rules in production, whereas the monitoring phase is focused on SLA and performance metrics.

D. The evaluation phase logs and traces live API calls in production, while the monitoring phase runs metrics on inference tables containing those traces.

**Answer: B**
