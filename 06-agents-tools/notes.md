# Module 06 — Agents, Tools & Multi-Step Workflows

## Why this module exists
RAG handles "look up → answer." Agents handle "look up → *decide what to do next* → call a tool → maybe loop → answer." The exam tests when to reach for an agent (Q20, Q39, Q44, Q78, Q109), what tools to wire in, and how to debug them (Q54, Q86, Q87, Q88, Q96).

---

## When to use an agent (vs a single RAG chain)

Reach for an agent when ANY of these are true:

- You need **multiple capabilities** (RAG + SQL + real-time lookup) — Q20, Q39, Q78, Q109
- The system needs to **choose between models or tools** based on the question — Q44
- The system must **reason step-by-step using external tool results** — Q54
- The response changes based on **sentiment or intent** detected earlier in the chain — Q57

## LangGraph + ReAct — the canonical build sequence (Q88 ✅)

```
1. Define or import the tools
2. Define the agent
3. Initialize the agent with ReAct, the LLM, and the tools
```

This is literal — memorize the order. Distractors rearrange the steps.

## ReAct vs CoT vs DSPy

| Framework | When | Q# |
|---|---|---|
| **Chain-of-Thought (CoT)** | Single-pass reasoning, NO tool calls | Q54 B (wrong for tool-using task) |
| **ReAct** | Reason → Act (tool) → Observe → repeat | Q54 ✅, Q88 |
| **DSPy** | Dynamic/adaptive prompting, no static template | Q96 ✅ (web analyst advisor) |
| **LangChain ReAct agent** | Python-first agentic flow | Q88 ✅ |

---

## Common tool patterns the exam tests

### RAG tool + Text-to-SQL tool (Q39, Q78, Q109)
- RAG tool for **unstructured** sources (PDFs, manuals, product descriptions).
- Text-to-SQL tool for **structured** sources (Delta tables: stock prices, failure rates, inventory).
- The orchestrator LLM routes by question type.

### Feature Serving for real-time Delta lookups (Q5, Q68)
When the answer depends on live Delta data (current showtimes, inventory counts), do NOT build a nightly-refreshed vector index — use **Feature Serving** on an Online Table synced from the Delta table. Least effort, most performant (Q68 A ✅).

### Vector retrieval for profile matching (Q4)
For "match an employee to a project scope":
- Tool 1: find available team members given project dates (date-filter query)
- Tool 2 (vector): embed team profiles + use the project scope as the query to retrieve best matches

Wrong distractors: iterating through team members and keyword-matching (Q4 B — O(n) and misses semantics); iterating with a similarity score (Q4 C — same O(n) problem; embedding once and searching is the shape vector search was built for).

### Router chain on sentiment (Q57)
Two-stage chain:
1. **Classify sentiment** of initial query with an LLM.
2. **Route to a different system prompt** based on classification.

Encoder-only BERT (Q57 A) doesn't generate; linear regression on sentiment (Q57 C) is over-engineered.

### Multi-step intent router (Q44, Q78)
"What type of question is this?" → route to `text-to-SQL` if structured-data, to `payment platform` if transactional, to `RAG tool` otherwise.

---

## Mosaic AI Agent Framework config mistakes (Q87)

Given:
```python
config_dict = {
    "prompt_template": "You are a trivia bot. Generate a trivia question based on the user's input.",
    "prompt_template_input_vars": ["user_input"],
    "model_serving_endpoint": "databricks-dbrx-instruct",
    "llm_parameters": {"temperature": 0.01, "max_tokens": 500},
}
```
The prompt references `user_input` in `prompt_template_input_vars` but **does not actually parse or reference it in the template itself** → the prompt never sees the user's input (Q87 A ✅).

---

## MLflow Tracing for agent debug (Q86)

When multi-step / multi-tool agents fail, `mlflow.evaluate` is not the tool — it evaluates output quality, not execution traces. The right answer is:

```python
mlflow.langchain.autolog()   # or mlflow.set_tracking_uri(...); trace decorators
```

MLflow tracing captures each tool call, inputs/outputs, latency per step — exactly what Q86 A describes.

---

## Deliverables

1. `01_react_agent_rag_plus_sql.py` — ReAct agent with RAG + Text-to-SQL tools
2. `02_router_multi_step.py` — intent router selects RAG vs SQL vs refusal
3. `03_feature_serving_lookup.py` — Feature Serving tool over an Online Table for Q5/Q68
4. `04_mlflow_tracing_debug.py` — enable MLflow tracing, find a broken tool
