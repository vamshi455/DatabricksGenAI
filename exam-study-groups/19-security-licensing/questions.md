# Group 19 — Security, Auth, Rate-Limiting, Licensing, DASF

**Paradigm:** Production-grade GenAI means using Databricks-native security levers — not ad-hoc ones. **Rate limits** before throttling code. **DASF-aligned guardrails** for model-inversion risk. **Open-licensed data** used *before* training begins, not after. **Service principals** for auth.

```mermaid
flowchart TD
    CONCERN[Concern] --> C1{Accidental high-volume<br/>billable calls}
    CONCERN --> C2{Model inversion attacks<br/>on a fine-tuned model}
    CONCERN --> C3{External-LLM cost control}
    CONCERN --> C4{Data licensing}
    CONCERN --> C5{Session credential reuse<br/>in notebook}

    C1 --> RL[Configure rate limiting<br/>on the Foundation Model endpoint]
    C2 --> AIG[DASF strategy:<br/>Implement AI guardrails<br/>users can configure + enforce]
    C3 --> RLE[Rate limit — queries/minute<br/>per group on endpoint]
    C4 --> LIC[Only use data explicitly<br/>open-licensed, follow license terms<br/>contact curators BEFORE use]
    C5 --> SDK[Databricks SDK / MLflow / OpenAI client<br/>all pick up session creds.<br/>REST API via requests does NOT]
```

**Licensing trap:** Reaching out to curators *after* you've already started using the data is *NOT* appropriate — do it *before*.

---

## Question: 12
When developing an LLM application, it's crucial to ensure that the data used for training the model complies with licensing requirements to avoid legal risks.
Which action is NOT appropriate to avoid legal risks?

A. Reach out to the data curators directly before you have started using the trained model to let them know.

B. Use any available data you personally created which is completely original and you can decide what license to use.

C. Only use data explicitly labeled with an open license and ensure the license terms are followed.

D. Reach out to the data curators directly after you have started using the trained model to let them know.

**Answer: D**

---

## Question: 49
When developing an LLM application, it's crucial to ensure that the data used for training the model complies with licensing requirements to avoid legal risks.

Which action is most appropriate to avoid legal risks?

A. Only use data explicitly labeled with an open license and ensure the license terms are followed.

B. Any LLM outputs are reasonable to use because they do not reveal the original sources of data directly.

C. Reach out to the data curators directly to gain written consent for using their data.

D. Use any publicly available data as public data does not have legal restrictions.

**Answer: A**

---

## Question: 73
A Generative AI Engineer who was prototyping an LLM system accidentally ran thousands of inference queries against a Foundation Model endpoint over the weekend. They want to take action to prevent this from unintentionally happening again in the future.

What action should they take?

A. Use prompt engineering to instruct the LLM endpoints to refuse too many subsequent queries.

B. Require that all development code which interfaces with a Foundation Model endpoint must be reviewed by a Staff level engineer before execution.

C. Build a pyfunc model which proxies to the Foundation Model endpoint and add throttling within the pyfune model.

D. Configure rate limiting on the Foundation Model endpoints.

**Answer: D**

---

## Question: 90
A Generative AI Engineer is deploying a customer-facing, fine-tuned LLM on their public website. Given the large investment the company put into fine tuning this model, and the proprietary nature of the tuning data, they are concerned about model inversion attacks.

Which of the following Databricks AI Security Framework (DASF) risk mitigation strategies are most relevant to this use case?

A. Implement AI guardrails to allow users to configure and enforce compliance

B. Leverage Databricks access control lists (ACLs) to configure permissions for accessing models

C. Use secure model features with Databricks Feature Store

D. Apply attribute-based access controls (ABAC) to limit unauthorized access

**Answer: A**

---

## Question: 105
A Data Engineer is configuring a Model Serving Endpoint that the Data Science team will use to interact with an external, proprietary Large Language Model (LLM). The Data Engineer wants to implement a mechanism to control costs associated with using the external model.
Which mechanism would most effectively control costs using Databricks-native features?

A. Add a limit to the number of output tokens returned by the LLM

B. Define and enforce an appropriate rate limit, measured by queries per minute, for the data science group's usage of the model serving endpoint

C. Define a monthly budget for the endpoint and disable the endpoint when the budget is exceeded

D. Turn off the model serving endpoint on nights and weekends when it's not in use

**Answer: B**
