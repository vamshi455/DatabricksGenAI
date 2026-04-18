# Group 13 — When to Fine-tune vs Prompt vs RAG

**Paradigm:** Fine-tuning is the **wrong hammer** for most RAG problems. Fine-tune only when the issue is **tone / style / format** that the prompt cannot enforce. Never fine-tune to **prevent hallucinations**, **enforce confidentiality**, or **fix retrieval**.

```mermaid
flowchart TD
    ISSUE[What's wrong with the output?] --> CLS{Category}
    CLS -->|Wrong facts / hallucination| RAG[Use RAG — add authoritative context]
    CLS -->|Leaks confidential data| ACL[Data access controls — NOT fine-tune]
    CLS -->|Wrong retrieval / wrong product| RETR[Fix chunking / embeddings / rerank]
    CLS -->|Tone, style, format| FT[Fine-tune OR few-shot<br/>prompt — pick cheapest first]
    CLS -->|Token / context overflow| CHUNK[Decrease chunks / retrieved k]

    NEUT[Normalize docs tone upstream] -.not helpful.-> FT
    CTX[Set chunk size = full<br/>model context window] -.wrong.-> COVER[X 'maximize coverage' antipattern]
    style ACL fill:#fff3cd
    style FT fill:#d4edda
```

---

## Question: 15
A Generative AI Engineer has developed an LLM application to answer questions about internal company policies. The Generative AI Engineer must ensure that the application doesn't hallucinate or leak confidential data.
Which approach should NOT be used to mitigate hallucination or confidential data leakage?

A. Add guardrails to filter outputs from the LLM before it is shown to the user

B. Fine-tune the model on your data, hoping it will learn what is appropriate and not

C. Limit the data available based on the user's access level

D. Use a strong system prompt to ensure the model aligns with your needs.

**Answer: B**

---

## Question: 38
A Generative AI Engineer is building an LLM to generate article summaries in the form of a type of poem, such as a haiku, given the article content.
However, the initial output from the LLM does not match the desired tone or style.
Which approach will NOT improve the LLM's response to achieve the desired response?

A. Provide the LLM with a prompt that explicitly instructs it to generate text in the desired tone and style

B. Use a neutralizer to normalize the tone and style of the underlying documents

C. Include few-shot examples in the prompt to the LLM

D. Fine-tune the LLM on a dataset of desired tone and style

**Answer: B**

---

## Question: 56
A Generative AI Engineer is building an LLM to generate article headlines given the article content. However, the initial output from the LLM does not match the desired tone or style.

Which approach would be most effective for adjusting the LLM's response to achieve the desired response?

A. Exclude any article headlines that do not match the desired output

B. Fine-tune the LLM on a dataset of desired tone and style

C. Provide the LLM with a prompt that explicitly instructs it to generate text in the desired tone and style

D. All of the above

**Answer: C**

---

## Question: 84
A Generative AI Engineer at an automotive company would like to build a question-answering chatbot to help customers answer specific questions about their vehicles. They have:
- A catalog with hundreds of thousands of cars manufactured since the 1960s
- Historical searches, with user queries and successful matches
- Descriptions of their own cars in multiple languages

They have already selected an open source LLM and created a test set of user queries. They need to discard techniques that will not help them build the chatbot.

Which do they discard?

A. Setting chunk size to match the model's context window to maximize coverage

B. Implementing metadata filtering based on car models and years

C. Fine-tuning an embedding model on automotive terminology

D. Adding few-shot examples for response generation

**Answer: A**
