# Module 05 — Building RAG Applications with LangChain

## Why this module exists
Q2, Q11, Q13, Q19, Q21, Q41, Q51, Q72, Q76, Q81, Q82 all boil down to: can you wire a retriever + a prompt + an LLM together correctly, and do you recognize the canonical RAG sequence on sight?

---

## The canonical RAG sequence (memorize)

```
Ingest from source
  → Index to Vector Search
  → User submits query to LLM
  → LLM retrieves relevant docs
  → LLM generates response
  → Evaluate model
  → Deploy via Model Serving
```

Q2, Q41, Q72 all test this exact ordering. Traps:
- "User submits query" first, before any indexing (Q2 D) — can't retrieve what isn't indexed.
- "Deploy" before "evaluate" — you'd ship untested.
- "Evaluate" before "generate a response" — nothing to evaluate yet.

Q41 diagram mapping: user query → `embedding model` → `vector search` → `context-augmented prompt` → `response-generating LLM`.

---

## Common LangChain code errors the exam uses

### Q13 — `LLMChain(prompt=prompt)` missing `llm=`
Correct:
```python
llm = LLMChain(llm=OpenAI(), prompt=prompt)
llm.generate([{"adjective":"funny"}])
```

### Q81 — `PromptTemplate()` missing `template=`
Correct:
```python
prompt_template = PromptTemplate(
    template=template_text,
    input_variables=["document_input"],
)
```

### Q82 — prompt chaining explanation
"Break down complex tasks into multiple independent subtasks → more comprehensive and accurate responses." (Not about latency, not about token cost reduction, not about reusability across use cases.)

### Q11 — best library for multi-step LLM workflow
**LangChain**. Not Pandas / TensorFlow / PySpark.

### Q51 — required chain components for chat + retrieval + memory
**Vector Stores + Conversation Buffer Memory**. Not "React Components" (trap — React is a UI framework, not ReAct), not "Chat loaders."

---

## Preprocess prompts via MLflow PyFunc (Q27)
Already covered in Module 04 — the RAG chain itself is typically logged as a PyFunc model for Model Serving (Module 08).

---

## End-to-end RAG chain we build

```
User query
  → PromptTemplate with context slot
  → Retriever (Databricks Vector Search on genai.silver.doc_chunks_index)
  → ChatDatabricks LLM (DBRX)
  → Output parser
  → ConversationBufferMemory (for chat history)
```

Backed by Module 03's index, so this notebook is the first place where everything previously built comes together.

---

## Deliverables

1. `01_fix_langchain_errors.py` — the Q13 / Q81 / Q11 / Q51 / Q82 error-recognition drills
2. `02_rag_chain_end_to_end.py` — full chain against Module 03's index
3. `03_conversational_rag_with_memory.py` — same chain with `ConversationBufferMemory`
