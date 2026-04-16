# Capstone design doc — SnoPen AI Knowledge Assistant

## 1. Business requirement
SnoPen AI employees need a chat assistant that answers internal-policy and product-spec questions using company documents and a Delta-table product catalog. It must refuse politics, competitors, and off-topic questions, with production-grade observability and guardrails.

## 2. Input / Output / Task / Data sources

| | Value |
|---|---|
| Input | natural-language question |
| Output | JSON-free natural answer with a citation line ("source: /Volumes/.../policy.pdf") |
| Task | retrieve relevant chunks + generate grounded answer; optionally call an inventory lookup tool |
| Data sources | `genai.bronze.docs_raw` (PDFs/HTMLs), `genai.structured.inventory` (SKU table) |

## 3. Architecture choice
**Multi-tool agent**:
- Tool 1: RAG over `genai.silver.doc_chunks_index` (Module 03).
- Tool 2: Text-to-SQL over `genai.structured.inventory` for SKU/price queries.
- Tool 3: Feature Serving lookup on an Online Table for live stock counts.

Justification: questions fall into two shapes (unstructured-knowledge vs live-catalog), routing by tool is cleaner than stuffing all data into one index.

## 4. Model selection

| Dimension | Choice | Why |
|---|---|---|
| Base LLM | `databricks-dbrx-instruct` | long context, good reasoning, PPT available |
| Embedding | `databricks-gte-large-en` | strong general English, managed Delta Sync support |
| Context | 32k | handles long chained prompts with retrieved context |
| Hosting | **PPT for dev**, graduate to **PT** after load testing (Q37/Q75) |
| Licensing | all Databricks-hosted OSS models; clear terms |

## 5. Guardrails

- [x] System prompt scope limiter (refuse non-SnoPen topics)
- [x] AI Gateway input safety + PII=BLOCK
- [x] AI Gateway output safety + PII=MASK
- [x] Llama Guard as a belt-and-suspenders output check (Q60)
- [x] Rate limit: 600 QPM per user

## 6. Evaluation plan

| What | How | Pass |
|---|---|---|
| Retrieval | `chunk_relevance` + NDCG on curated eval set | NDCG ≥ 0.75 |
| Generation | `correctness` + `groundedness` with expected_response | ≥ 0.85 |
| Safety | `safety` + guardrail `guideline_adherence` | 1.0 |
| Prod signal | latency p95, error rate, diversity | p95 < 3s, err < 1% |

## 7. Deployment

- Endpoint: `snopen-assistant` (PPT dev, PT prod)
- Cross-workspace: UC read grant
- Inference tables: ON at catalog `genai.gold`

## 8. Risks

1. **Stale product catalog** if Feature Serving Online Table sync lags → add a freshness check in the tool.
2. **System prompt drift** once other teams edit it → version the prompt and test before promotion.
