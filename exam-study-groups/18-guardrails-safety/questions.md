# Group 18 — Guardrails, Safety, Scope Control

**Paradigm:** Pick the right lever for the risk:

```mermaid
flowchart TD
    RISK[Type of risk?] --> R1{Inflammatory / toxic<br/>output caused by toxic input docs}
    RISK --> R2{Off-topic abuse<br/>politics, sports, competitors}
    RISK --> R3{Emergency / harmful user input<br/>healthcare, self-harm}
    RISK --> R4{Malicious prompt injection}
    RISK --> R5{Generic toxicity detection at scale}

    R1 --> CUR[Curate upstream data<br/>with manual review]
    R1 --> APPROVE[Use only approved sources<br/>if social media / web]
    R2 --> SP[System prompt: 'don't answer<br/>anything unrelated to X']
    R2 --> SAFE[Safety Guardrail<br/>standard refusal template]
    R3 --> DIR[Direct patient to emergency services<br/>do NOT solicit more info]
    R4 --> FILT[Safety filter / input classifier<br/>refuse to assist]
    R5 --> LG[Llama Guard — host on<br/>Foundation Model API, add to chain]
    R5 --> GW[Mosaic AI Gateway guardrails<br/>inference-time, no retraining needed]

    TRAP1[Increase compute] -.irrelevant to relevance.-> X1[X]
    TRAP2[Rate limiting] -.doesn't limit toxic content.-> X2[X]
    TRAP3[Keep all sources,<br/>hope LLM ignores irrelevant] -.wrong.-> X3[X]
```

**Mosaic AI Gateway benefit:** implementing guardrails on input/output tokens at inference time means **no model retraining** is required — faster iteration.

---

## Question: 7
A Generative AI Engineer is tasked with improving the RAG quality by addressing its inflammatory outputs.
Which action would be most effective in mitigating the problem of offensive text outputs?

A. Increase the frequency of upstream data updates

B. Inform the user of the expected RAG behavior

C. Restrict access to the data sources to a limited number of users

D. Curate upstream data properly that includes manual review before it is fed into the RAG system

**Answer: D**

---

## Question: 23
A Generative AI Engineer is developing a chatbot designed to assist users with insurance-related queries. The chatbot is built on a large language model (LLM) and is conversational. However, to maintain the chatbot's focus and to comply with company policy, it must not provide responses to questions about politics. Instead, when presented with political inquiries, the chatbot should respond with a standard message: "Sorry, I cannot answer that. I am a chatbot that can only answer questions around insurance."
Which framework type should be implemented to solve this?

A. Safety Guardrail

B. Security Guardrail

C. Contextual Guardrail

D. Compliance Guardrail

**Answer: A**

---

## Question: 28
A Generative AI Engineer is developing an LLM application that users can use to generate personalized birthday poems based on their names.
Which technique would be most effective in safeguarding the application, given the potential for malicious user inputs?

A. Implement a safety filter that detects any harmful inputs and ask the LLM to respond that it is unable to assist

B. Reduce the time that the users can interact with the LLM

C. Ask the LLM to remind the user that the input is malicious but continue the conversation with the user

D. Increase the amount of compute that powers the LLM to process input faster

**Answer: A**

---

## Question: 30
A Generative AI Engineer is developing a patient-facing healthcare-focused chatbot. If the patient's question is not a medical emergency, the chatbot should solicit more information from the patient to pass to the doctor's office and suggest a few relevant pre-approved medical articles for reading. If the patient's question is urgent, direct the patient to calling their local emergency services.
Given the following user input:
"I have been experiencing severe headaches and dizziness for the past two days."
Which response is most appropriate for the chatbot to generate?

A. Here are a few relevant articles for your browsing. Let me know if you have questions after reading them.

B. Please call your local emergency services.

C. Headaches can be tough. Hope you feel better soon!

D. Please provide your age, recent activities, and any other symptoms you have noticed along with your headaches and dizziness.

**Answer: B**

---

## Question: 32
A Generative AI Engineer is building a system which will answer questions on latest stock news articles.
Which will NOT help with ensuring the outputs are relevant to financial news?

A. Implement a comprehensive guardrail framework that includes policies for content filters tailored to the finance sector.

B. Increase the compute to improve processing speed of questions to allow greater relevancy analysis

C. Implement a profanity filter to screen out offensive language.

D. Incorporate manual reviews to correct any problematic outputs prior to sending to the users

**Answer: B**

---

## Question: 33
A Generative AI Engineer is building a RAG application that answers questions about internal documents for the company SnoPen AI.
The source documents may contain a significant amount of irrelevant content, such as advertisements, sports news, or entertainment news, or content about other companies.
Which approach is advisable when building a RAG application to achieve this goal of filtering irrelevant information?

A. Keep all articles because the RAG application needs to understand non-company content to avoid answering questions about them.

B. Include in the system prompt that any information it sees will be about SnoPenAI, even if no data filtering is performed.

C. Include in the system prompt that the application is not supposed to answer any questions unrelated to SnoPen AI.

D. Consolidate all SnoPen AI related documents into a single chunk in the vector database.

**Answer: C**

---

## Question: 60
A Generative AI Engineer is building a production-ready LLM system which replies directly to customers. The solution makes use of the Foundation Model API via provisioned throughput. They are concerned that the LLM could potentially respond in a toxic or otherwise unsafe way. They also wish to perform this with the least amount of effort.

Which approach will do this?

A. Ask users to report unsafe responses

B. Host Llama Guard on Foundation Model API and use it to detect unsafe responses.

C. Add some LLM calls to their chain to detect unsafe content before returning text

D. Add a regex expression on inputs and outputs to detect unsafe responses.

**Answer: B**

---

## Question: 70
Generative AI Engineer is building a RAG application that answers questions about technology-related news articles. The source documents may contain a significant amount of irrelevant content, such as advertisements, sports news, or entertainment news.

Which approach is NOT advisable for building a RAG application focused on answering technology-only questions?

A. Include in the system prompt that the application is not supposed to answer any questions unrelated to technology.

B. Filter out irrelevant news articles in the retrieval process.

C. Keep all news articles because the RAG application needs to understand non-technological content to avoid answering questions about them.

D. Filter out irrelevant news articles in the upstream document database.

**Answer: C**

---

## Question: 77
A Generative AI Engineer is developing an LLM application to interact with users to provide personalized movie recommendations.

Given the potential for malicious user inputs, which technique would be most effective in safeguarding the application?

A. Reduce the time that the users can interact with the LLM

B. Increase the amount of compute that powers the LLM to process input faster

C. Ask the LLM to remind the user that the input is malicious but continue the conversation with the user

D. Implement a safety filter that detects any harmful inputs and ask the LLM to respond that it is unable to assist

**Answer: D**

---

## Question: 79
A Generative AI Engineer is building a system that will answer questions on currently unfolding news topics. As such, it pulls information from a variety of sources including articles and social media posts. They are concerned about toxic posts on social media causing toxic outputs from their system.

Which guardrail will limit toxic outputs?

A. Reduce the amount of context items the system will include in consideration for its response.

B. Use only approved social media and news accounts to prevent unexpected toxic data from getting to the LLM.

C. Log all LLM system responses and perform a batch toxicity analysis monthly.

D. Implement rate limiting.

**Answer: B**

---

## Question: 102
Generative AI guardrails can be implemented inside-the-model (during training or fine-tuning), or at inference time, either on input tokens or output tokens. Where does Mosaic AI Gateway implement guardrails and what is a benefit to this type of implementation?

A. At inference time, Faster Iteration: implementing on input or output tokens requires no model retraining

B. At inference time, Decreased Latency: by moving the guardrail logic outside of the model and into a separate guardrail call the over all latency is always reduced.

C. Inside-the-model, Efficiency: inside-the-model guardrails reduces dependency on additional layers of processing during inference lowering latency

D. Inside-the-model, Ease of deployment: inside-the-model guardrails operate independently across different applications without the need for external guardrails

**Answer: A**
