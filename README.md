# DatabricksGenAI — Certified Generative AI Engineer Associate Study Project

A hands-on project that turns every concept on the **Databricks Certified Generative AI Engineer Associate** exam into runnable code on Databricks. Each module maps to specific practice questions so studying is "build → run → map to Q#."

## How to use this repo

1. Clone into a Databricks Repo (or import as a Git Folder).
2. Attach a DBR **15.x ML or later** cluster with Unity Catalog enabled.
3. Work through modules **01 → 10 → capstone** in order. Each module is self-contained and consumes artifacts from the previous one.
4. After each module, open `mapped-questions.md` and answer each referenced Q# from the practice PDF without peeking.

## Module index

| # | Module | Focus |
|---|---|---|
| 01 | [Foundations & Solution Design](01-foundations/) | Requirements → input/output → task → architecture decisions |
| 02 | [Data Prep, Parsing & Chunking](02-data-prep-chunking/) | PDF/HTML parsing, 5 chunking strategies, Delta bronze/silver |
| 03 | [Embeddings & Vector Search](03-embeddings-vector-search/) | Embedding selection, Delta Sync index, metadata filter, rerank |
| 04 | [Prompting & LLM Selection](04-prompting-llm-selection/) | Few-shot, JSON, CoT, model picks by task |
| 05 | [RAG with LangChain](05-rag-langchain/) | PromptTemplate, LLMChain, ConversationBufferMemory, full RAG |
| 06 | [Agents, Tools & Workflows](06-agents-tools/) | LangGraph/ReAct, routing, Feature Serving, Text-to-SQL |
| 07 | [Evaluation](07-evaluation/) | MLflow Evaluate, built-in judges, BLEU/ROUGE/NDCG |
| 08 | [Deployment & Model Serving](08-deployment-serving/) | UC registration, PT vs PPT vs External Models, `ai_query` |
| 09 | [Monitoring](09-monitoring/) | Inference Tables, Lakeview dashboards |
| 10 | [Guardrails, Security & Compliance](10-guardrails-security/) | Llama Guard, Mosaic AI Gateway, DASF, auth, licensing |
| ★ | [Capstone — SnoPen AI Assistant](capstone/) | Everything end-to-end on one real scenario |
| ? | [Quiz — 110 Qs mapped](quiz/) | Every exam Q mapped to the module that teaches it |

## Stack

- Databricks Runtime 15.x ML
- Unity Catalog (`genai.bronze.*`, `genai.silver.*`, `genai.gold.*`)
- Mosaic AI Vector Search
- Mosaic AI Model Serving — Foundation Model APIs (PPT + PT)
- Mosaic AI Agent Framework + MLflow 2.x (logging, tracing, eval)
- LangChain + LangGraph
- Llama Guard for output safety
- Mosaic AI Gateway for inference-time guardrails

## Notebook format

Notebooks use the Databricks **source-format** (`.py` with `# COMMAND ----------` cell delimiters). This keeps diffs reviewable in git and syncs cleanly via Databricks Repos, `databricks sync`, or Git Folders — no `.ipynb` conversion needed.

## Unity Catalog layout used throughout

```
genai.bronze.docs_raw           -- parsed raw documents
genai.silver.doc_chunks         -- chunked + metadata, CDF enabled
genai.silver.doc_chunks_self    -- chunks with self-managed embeddings
genai.gold.eval_set             -- evaluation Q&A set
genai.gold.inference_logs       -- inference table sink (auto-created)
```

## Local dev

```bash
pip install -r requirements.txt
```

Most notebooks are designed to run **inside a Databricks workspace**. Local runs are limited to chunking and prompt experiments (Modules 02 and 04).
