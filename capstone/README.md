# Capstone — SnoPen AI Knowledge Assistant

Builds one end-to-end system that exercises every module. Scenario based on Q33's SnoPen AI setup.

## Scenario

SnoPen AI (fictional) needs an internal assistant that can:
1. Answer employee questions from company PDFs + HTML pages.
2. Look up current product specs from a Delta table.
3. Refuse off-topic questions (competitors, politics, sports).
4. Run evaluations before deployment.
5. Be deployed to a UC-registered serving endpoint with monitoring and guardrails.

## How modules map to this capstone

| Step | Module | Notebook |
|---|---|---|
| 1. Design doc | 01 | `01_design_doc.md` |
| 2. Ingest + chunk + Delta silver | 02 | `02_ingest_chunk.py` |
| 3. Embed + Vector Search index | 03 | `03_vector_index.py` |
| 4. Prompt + model selection | 04 | `04_prompts.py` |
| 5. RAG chain + tools | 05 + 06 | `05_chain_with_tools.py` |
| 6. Evaluate | 07 | `06_evaluate.py` |
| 7. Log, register, deploy | 08 | `07_deploy.py` |
| 8. Enable inference table + dashboard | 09 | `08_monitor.sql` |
| 9. Turn on Gateway guardrails + Llama Guard | 10 | `09_guardrails.py` |

## Run order

1. Fill out `01_design_doc.md`.
2. Upload your sample PDFs/HTMLs to `/Volumes/genai/bronze/source_docs/`.
3. Run notebooks 2 → 9 in order on the same cluster.
4. Hit the endpoint from a notebook to populate the inference table.
5. Open the Lakeview dashboard (see `08_monitor.sql`) to watch traffic.
6. Take the full 110-Q PDF timed.
