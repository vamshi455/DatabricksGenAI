# Certified Generative AI Engineer Associate — 110 Questions Grouped by Paradigm

Every question from `certified-generative-ai-engineer-associate.pdf` is placed **verbatim** (question + choices + answer) into one of 19 paradigm groups below. Each group folder contains a single `questions.md` with a **Mermaid diagram** at the top that captures the common mental model for that question type, then the questions.

Mermaid diagrams render natively when this repo is viewed on GitHub.

## Groups

| # | Folder | Paradigm | Qs |
|---|---|---|---|
| 01 | [01-solution-design-io](01-solution-design-io/questions.md) | Input → Output → Task decomposition for business scenarios | 4, 20, 21, 26, 44, 55, 57, 64, 76, 78 |
| 02 | [02-rag-pipeline-steps](02-rag-pipeline-steps/questions.md) | End-to-end RAG build & deploy step ordering | 2, 19, 41, 72 |
| 03 | [03-data-source-selection](03-data-source-selection/questions.md) | Which sources actually contain the answer | 10 |
| 04 | [04-parsing-pdf-html](04-parsing-pdf-html/questions.md) | Extracting text from PDF / HTML / scraped docs | 43, 71, 108 |
| 05 | [05-chunking-strategies](05-chunking-strategies/questions.md) | Chunk size, strategy, overlap, hierarchy | 1, 31, 59, 85, 95, 107 |
| 06 | [06-storing-chunks-delta](06-storing-chunks-delta/questions.md) | DataFrame shape for Vector Search ingestion | 34, 52, 104 |
| 07 | [07-embedding-model-selection](07-embedding-model-selection/questions.md) | Choosing embedding model + dimension | 8, 65, 98 |
| 08 | [08-vector-search-index](08-vector-search-index/questions.md) | Index type, metadata filtering, ANN | 24, 48, 74, 97 |
| 09 | [09-retrieval-quality-reranking](09-retrieval-quality-reranking/questions.md) | Fixing wrong-retrieval / irrelevant results | 22, 91, 94 |
| 10 | [10-prompt-engineering](10-prompt-engineering/questions.md) | Format control, JSON, few-shot, classification | 14, 16, 18, 50, 61, 63, 100 |
| 11 | [11-langchain-code](11-langchain-code/questions.md) | LangChain syntax, chains, memory, templates | 11, 13, 51, 81, 82 |
| 12 | [12-model-selection](12-model-selection/questions.md) | Picking an LLM by task, cost, confidentiality | 9, 17, 42, 45, 46, 53, 69, 83 |
| 13 | [13-fine-tuning-decisions](13-fine-tuning-decisions/questions.md) | When to fine-tune vs prompt vs RAG | 15, 38, 56, 84 |
| 14 | [14-agents-and-tools](14-agents-and-tools/questions.md) | ReAct, LangGraph, routing, Feature Serving, Text-to-SQL | 5, 39, 54, 68, 87, 88, 96, 109 |
| 15 | [15-evaluation](15-evaluation/questions.md) | MLflow Evaluate, judges, BLEU/ROUGE/NDCG | 29, 35, 40, 62, 80, 99 |
| 16 | [16-deployment-serving](16-deployment-serving/questions.md) | UC model registration, PT vs PPT, `ai_query` | 25, 27, 36, 37, 58, 66, 75, 89, 101, 103, 110 |
| 17 | [17-monitoring](17-monitoring/questions.md) | Inference Tables, metrics, MLflow tracing | 3, 6, 47, 67, 86, 92, 93, 106 |
| 18 | [18-guardrails-safety](18-guardrails-safety/questions.md) | Llama Guard, Mosaic AI Gateway, scope limits | 7, 23, 28, 30, 32, 33, 60, 70, 77, 79, 102 |
| 19 | [19-security-licensing](19-security-licensing/questions.md) | Auth, rate-limit, DASF, data licensing | 12, 49, 73, 90, 105 |

## How to study
1. Open a group folder.
2. Absorb the diagram — that is the mental model the question family tests.
3. Cover the answers, work the questions, then compare.
4. If you miss one, the diagram is the thing to re-study, not the individual fact.
