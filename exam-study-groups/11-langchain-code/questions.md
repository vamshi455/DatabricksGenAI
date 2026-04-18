# Group 11 — LangChain Code: Chains, Memory, Templates

**Paradigm:** LangChain is the go-to library for multi-step LLM workflows. Know the **constructor shapes**: `LLMChain(llm=..., prompt=...)`, `PromptTemplate(input_variables=..., template=...)`, and the **three required pieces** of a conversational RAG app: vector store + memory + LLM.

```mermaid
flowchart LR
    PT[PromptTemplate<br/>input_variables=[...]<br/>template='...{var}...']
    PT --> LC[LLMChain<br/>llm=OpenAI<br/>prompt=PromptTemplate]
    LC --> RUN[llm.generate[<br/>  'adjective':'funny'<br/>]]

    CHAT[Conversational chat app]
    CHAT --> V[Vector Stores<br/>knowledge retrieval]
    CHAT --> M[Conversation Buffer Memory<br/>chat history]
    CHAT --> L[LLM response]

    CHAIN[Prompt chaining]
    CHAIN --> BENEFIT[Break complex task into<br/>independent sub-tasks<br/>= more accurate + complete]
```

**Common bugs:**
- `PromptTemplate()` missing `template=` arg → error
- `LLMChain(prompt=...)` without `llm=...` → error
- Mosaic Agent config missing `input_vars` parsing → agent ignores user input

---

## Question: 11
What is the most suitable library for building a multi-step LLM-based workflow?

A. Pandas

B. TensorFlow

C. PySpark

D. LangChain

**Answer: D**

---

## Question: 13
A Generative AI Engineer is testing a simple prompt template in LangChain using the code below, but is getting an error.

```python
from langchain.chains import LLMChain
from langchain_community.llms import OpenAI
from langchain_core.prompts import PromptTemplate

prompt_template = "Tell me a {adjective} joke"

prompt = PromptTemplate(
    input_variables=["adjective"],
    template=prompt_template
)

llm = LLMChain(prompt=prompt)
llm.generate([{"adjective": "funny"}])
```

Assuming the API key was properly defined, what change does the Generative AI Engineer need to make to fix their chain?

A.
```python
prompt_template = "Tell me a {adjective} joke"

prompt = PromptTemplate(
    input_variables=["adjective"],
    template=prompt_template
)

llm = LLMChain(prompt=prompt)
llm.generate("funny")
```

B.
```python
prompt_template = "Tell me a {adjective} joke"

prompt = PromptTemplate(
    input_variables=["adjective"],
    template=prompt_template
)

llm = LLMChain(prompt=prompt.format("funny"))
llm.generate()
```

C.
```python
prompt_template = "Tell me a {adjective} joke"

prompt = PromptTemplate(
    input_variables=["adjective"],
    template=prompt_template
    llm=OpenAI()
)

llm = LLMChain(prompt=prompt)
llm.generate([{"adjective": "funny"}])
```

D.
```python
prompt_template = "Tell me a {adjective} joke"

prompt = PromptTemplate(
    input_variables=["adjective"],
    template=prompt_template
)

llm = LLMChain(llm=OpenAI(), prompt=prompt)
llm.generate([{"adjective": "funny"}])
```

**Answer: D**

---

## Question: 51
Which TWO chain components are required for building a basic LLM-enabled chat application that includes conversational capabilities, knowledge retrieval, and contextual memory? (Choose two.)

A. Vector Stores

B. Conversation Buffer Memory

C. External tools

D. Chat loaders

E. React Components

**Answer: AB**

---

## Question: 81
A Generative AI Engineer is using LangChain to assist a museum in classifying documents and using this code:

```python
from langchain import PromptTemplate

template_text = """
You are an automated archeological assistant helping identify documents relevant to ancient Egypt. If the
document is relevant return "relevant", else return "irrelevant" with no additional text.
Document:" {document_input}"
Response:
"""

prompt_template = PromptTemplate(
    input_variables=["document_input"]
)

completed_prompt = prompt_template.format(
    document_input=document_input
)
```

Their code results in an error.

What do they need to change in order to fix this template?

A. Provide an LLM argument to PromptTemplate()

B. Provide template and LLM arguments to PromptTemplate()

C. Omit PromptTemplate(), it is only used for multi-part templates

D. Provide a template argument to PromptTemplate()

**Answer: D**

---

## Question: 82
A Generative AI Engineer has been reviewing issues with their company's LLM based question-answering assistant and has determined that a technique called prompt chaining could help alleviate some performance concerns. However, to suggest this to their team, they have to clearly explain how it works and how it can benefit their question-answering assistant.

Which explanation do they communicate to the team?

A. It allows you to break down complex tasks into multiple independent subtasks. This enables the assistant to generate more comprehensive and accurate responses.

B. It allows you to reduce the latency of your applications. By having multiple chains participating in the response as a chain, you increase the rate at which the response is generated.

C. It allows you to decrease the effort involved in crafting a prompt. Chains make it possible to reuse prompt text across multiple different use cases.

D. It reduces the average cost of a typical request. Chains make more efficient use of the tokens produced to generate higher quality responses with fewer tokens.

**Answer: A**
