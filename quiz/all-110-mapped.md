# All 110 exam questions → module that teaches them

| Q# | Topic | Primary module | Key file |
|---|---|---|---|
| 1   | Chunking eval methodology | 02, 07 | `02-data-prep-chunking/notes.md`, `07-evaluation/notebooks/04_task_specific_metrics.py` |
| 2   | Canonical RAG build+deploy sequence | 05 | `05-rag-langchain/notebooks/02_rag_chain_end_to_end.py` |
| 3   | Throughput is the right prod metric | 09 | `09-monitoring/notes.md` |
| 4   | Vector search for profile matching | 01, 06 | `01-foundations/notes.md` |
| 5   | Feature Serving for real-time updates | 06 | `06-agents-tools/notebooks/03_feature_serving_lookup.py` |
| 6   | Inference Tables | 09 | `09-monitoring/notebooks/01_enable_inference_table.py` |
| 7   | Curate upstream data for toxicity | 10 | `10-guardrails-security/notes.md` |
| 8   | Match embedding context to chunk size | 03 | `03-embeddings-vector-search/notes.md` |
| 9   | Smaller domain-specific LLM for cost | 04 | `04-prompting-llm-selection/notes.md` |
| 10  | Data-source selection for root-cause tickets | 01 | `01-foundations/notes.md` |
| 11  | LangChain for multi-step | 05 | `05-rag-langchain/notebooks/01_fix_langchain_errors.py` |
| 12  | Licensing: contact curators BEFORE use | 10 | `10-guardrails-security/notebooks/04_licensing_and_auth_checklist.md` |
| 13  | `LLMChain(llm=, prompt=)` fix | 05 | `05-rag-langchain/notebooks/01_fix_langchain_errors.py` |
| 14  | Few-shot for format control | 04 | `04-prompting-llm-selection/notebooks/01_prompt_patterns.py` |
| 15  | Fine-tune does NOT prevent leak/hallucination | 01, 10 | `01-foundations/notes.md` |
| 16  | Labeled classification prompt + JSON | 04 | `04-prompting-llm-selection/notebooks/01_prompt_patterns.py` |
| 17  | Llama2-70B self-hosted for confidential | 04 | `04-prompting-llm-selection/notes.md` |
| 18  | JSON-with-example extraction prompt | 04 | `04-prompting-llm-selection/notebooks/01_prompt_patterns.py` |
| 19  | Prompt + retriever + LLM for cheap QA | 05 | `05-rag-langchain/notes.md` |
| 20  | Agent with tools | 06 | `06-agents-tools/notebooks/01_react_agent_rag_plus_sql.py` |
| 21  | HR RAG shape | 05 | `05-rag-langchain/notebooks/02_rag_chain_end_to_end.py` |
| 22  | Improve retrieval relevance | 03 | `03-embeddings-vector-search/notebooks/04_reranking_and_hybrid.py` |
| 23  | "Safety Guardrail" terminology | 10 | `10-guardrails-security/notes.md` |
| 24  | Next call after `create_endpoint` | 03 | `03-embeddings-vector-search/notebooks/02_create_delta_sync_index.py` |
| 25  | Env-var secrets on endpoint | 08 | `08-deployment-serving/notebooks/04_secrets_and_auth.py` |
| 26  | Buttons output → restaurant booking task | 01 | `01-foundations/notes.md` |
| 27  | PyFunc preprocess | 04 | `04-prompting-llm-selection/notebooks/03_pyfunc_preprocess.py` |
| 28  | Input safety filter for malicious input | 10 | `10-guardrails-security/notebooks/01_input_output_filters.py` |
| 29  | Safety eval = accuracy + relevance | 07 | `07-evaluation/notes.md` |
| 30  | Urgent symptoms → emergency services | 10 | `10-guardrails-security/notes.md` |
| 31  | Token budget: fewer retrievals + smaller chunks | 02 | `02-data-prep-chunking/notes.md` |
| 32  | "Increase compute" is NOT safety | 10 | `10-guardrails-security/notes.md` |
| 33  | System-prompt scope limiter | 04, 10 | `04-prompting-llm-selection/notebooks/01_prompt_patterns.py` |
| 34  | One chunk per row + unique ID | 02 | `02-data-prep-chunking/notebooks/04_write_chunks_delta.py` |
| 35  | Separate retrieval+generation eval | 07 | `07-evaluation/notebooks/02_mlflow_evaluate_rag.py` |
| 36  | Log→UC→Serve path | 08 | `08-deployment-serving/notebooks/01_log_and_register_chain.py` |
| 37  | PPT when volume < PT threshold | 08 | `08-deployment-serving/notebooks/02_endpoint_type_decision.py` |
| 38  | Prompt or fine-tune for tone | 01, 04 | `01-foundations/notes.md` |
| 39  | Agent with SQL + web tools | 06 | `06-agents-tools/notebooks/01_react_agent_rag_plus_sql.py` |
| 40  | Diversity of responses for engagement | 07, 09 | `07-evaluation/notebooks/04_task_specific_metrics.py` |
| 41  | RAG diagram mapping | 05 | `05-rag-langchain/notes.md` |
| 42  | CodeLlama for multi-language code | 04 | `04-prompting-llm-selection/notebooks/02_model_selection_comparison.py` |
| 43  | `unstructured` for PDFs | 02 | `02-data-prep-chunking/notebooks/01_parse_pdf_unstructured.py` |
| 44  | Multi-step intent router | 06 | `06-agents-tools/notebooks/02_router_multi_step.py` |
| 45  | DBRX for long-context OSS | 04 | `04-prompting-llm-selection/notebooks/02_model_selection_comparison.py` |
| 46  | Whisper for STT | 04 | `04-prompting-llm-selection/notes.md` |
| 47  | Inference Tables | 09 | `09-monitoring/notebooks/01_enable_inference_table.py` |
| 48  | LSH vs HNSW eval via cosine | 03 | `03-embeddings-vector-search/notebooks/04_reranking_and_hybrid.py` |
| 49  | Open-licensed data only | 10 | `10-guardrails-security/notebooks/04_licensing_and_auth_checklist.md` |
| 50  | Classification prompt shape | 04 | `04-prompting-llm-selection/notebooks/01_prompt_patterns.py` |
| 51  | Vector Stores + ConversationBufferMemory | 05 | `05-rag-langchain/notebooks/03_conversational_rag_with_memory.py` |
| 52  | Flatten to one chunk/row + unique ID | 02 | `02-data-prep-chunking/notebooks/04_write_chunks_delta.py` |
| 53  | CodeLlama for code | 04 | `04-prompting-llm-selection/notebooks/02_model_selection_comparison.py` |
| 54  | ReAct for tool-using reasoning | 06 | `06-agents-tools/notebooks/01_react_agent_rag_plus_sql.py` |
| 55  | "Invite long questions" is NOT useful | 01 | `01-foundations/notes.md` |
| 56  | Prompt for tone | 04 | `04-prompting-llm-selection/notes.md` |
| 57  | Sentiment classify→route system prompt | 06 | `06-agents-tools/notebooks/02_router_multi_step.py` |
| 58  | Service-principal PAT | 08, 10 | `08-deployment-serving/notebooks/04_secrets_and_auth.py` |
| 59  | Section header prefix + larger chunks | 02 | `02-data-prep-chunking/notebooks/03_chunking_strategies.py` |
| 60  | Llama Guard on FM API for output | 10 | `10-guardrails-security/notebooks/01_input_output_filters.py` |
| 61  | JSON with concrete example | 04 | `04-prompting-llm-selection/notebooks/01_prompt_patterns.py` |
| 62  | BLEU for translation eval | 07 | `07-evaluation/notebooks/04_task_specific_metrics.py` |
| 63  | Few-shot to strip reasoning | 04 | `04-prompting-llm-selection/notebooks/01_prompt_patterns.py` |
| 64  | Input/output design for retail bot | 01 | `01-foundations/notes.md` |
| 65  | Domain-match beats MTEB | 03 | `03-embeddings-vector-search/notebooks/01_embedding_model_comparison.py` |
| 66  | UC read grant for cross-workspace | 08 | `08-deployment-serving/notebooks/01_log_and_register_chain.py` |
| 67  | MMLU is NOT a prod metric | 07, 09 | `07-evaluation/notebooks/04_task_specific_metrics.py` |
| 68  | Feature Serving > DB/VS for live Delta | 06 | `06-agents-tools/notebooks/03_feature_serving_lookup.py` |
| 69  | Read model card training data | 03, 04 | `03-embeddings-vector-search/notes.md` |
| 70  | System-prompt scope limiter | 04, 10 | `04-prompting-llm-selection/notebooks/01_prompt_patterns.py` |
| 71  | `beautifulsoup` for HTML | 02 | `02-data-prep-chunking/notebooks/02_parse_html_bs4.py` |
| 72  | Canonical RAG sequence | 05 | `05-rag-langchain/notebooks/02_rag_chain_end_to_end.py` |
| 73  | Rate limit on FM endpoint | 08 | `08-deployment-serving/notebooks/02_endpoint_type_decision.py` |
| 74  | Metadata columns for date/topic filter | 03 | `03-embeddings-vector-search/notebooks/03_metadata_filtering.py` |
| 75  | PT for high-volume + SLA | 08 | `08-deployment-serving/notebooks/02_endpoint_type_decision.py` |
| 76  | RAG for instruction manuals | 05 | `05-rag-langchain/notebooks/02_rag_chain_end_to_end.py` |
| 77  | Input safety filter | 10 | `10-guardrails-security/notebooks/01_input_output_filters.py` |
| 78  | Multi-step workflow router | 06 | `06-agents-tools/notebooks/02_router_multi_step.py` |
| 79  | Approved sources for toxic-prone data | 10 | `10-guardrails-security/notes.md` |
| 80  | Eval with MLflow built-ins | 07 | `07-evaluation/notebooks/02_mlflow_evaluate_rag.py` |
| 81  | `PromptTemplate(template=)` fix | 05 | `05-rag-langchain/notebooks/01_fix_langchain_errors.py` |
| 82  | Prompt chaining → subtask decomposition | 05 | `05-rag-langchain/notebooks/01_fix_langchain_errors.py` |
| 83  | Big Code Leaderboard + params for code FT | 03, 04 | `03-embeddings-vector-search/notes.md` |
| 84  | Discard "chunk = context window" | 02, 03 | `03-embeddings-vector-search/notes.md` |
| 85  | Windowed summarization for legal | 02 | `02-data-prep-chunking/notebooks/03_chunking_strategies.py` |
| 86  | MLflow Tracing to debug agents | 06 | `06-agents-tools/notebooks/04_mlflow_tracing_debug.py` |
| 87  | `prompt_template_input_vars` not interpolated | 06 | `06-agents-tools/notebooks/04_mlflow_tracing_debug.py` |
| 88  | LangGraph build sequence | 06 | `06-agents-tools/notebooks/01_react_agent_rag_plus_sql.py` |
| 89  | `requests` is the odd one out for creds | 08 | `08-deployment-serving/notebooks/04_secrets_and_auth.py` |
| 90  | DASF AI guardrails vs model inversion | 10 | `10-guardrails-security/notebooks/03_dasf_model_inversion.py` |
| 91  | Reranker fixes mis-ordering | 03 | `03-embeddings-vector-search/notebooks/04_reranking_and_hybrid.py` |
| 92  | Operational metrics auto-captured | 09 | `09-monitoring/notes.md` |
| 93  | Inference Tables | 09 | `09-monitoring/notebooks/01_enable_inference_table.py` |
| 94  | Hybrid + metadata; discard response FT | 03 | `03-embeddings-vector-search/notebooks/04_reranking_and_hybrid.py` |
| 95  | Hierarchical chunking fixes fragmentation | 02 | `02-data-prep-chunking/notebooks/03_chunking_strategies.py` |
| 96  | DSPy for dynamic prompting | 06 | `06-agents-tools/notes.md` |
| 97  | Delta Sync w/ managed embeddings | 03 | `03-embeddings-vector-search/notebooks/02_create_delta_sync_index.py` |
| 98  | Captioning vs CLIP tradeoffs | 03 | `03-embeddings-vector-search/notes.md` |
| 99  | Judges needing ground truth | 07 | `07-evaluation/notebooks/03_judge_deep_dive.py` |
| 100 | Vector search is least useful for extraction | 01 | `01-foundations/notes.md` decision tree |
| 101 | `ai_query` + PT for 1M tickets | 08 | `08-deployment-serving/notebooks/03_ai_query_batch.py` |
| 102 | Inference-time guardrails → faster iter | 10 | `10-guardrails-security/notebooks/02_mosaic_ai_gateway_guardrails.py` |
| 103 | `resources=[...]` required on PyFunc log | 08 | `08-deployment-serving/notebooks/01_log_and_register_chain.py` |
| 104 | CDF must be on for Delta Sync index | 02, 03 | `02-data-prep-chunking/notebooks/04_write_chunks_delta.py` |
| 105 | QPM rate limit on external models | 08 | `08-deployment-serving/notebooks/02_endpoint_type_decision.py` |
| 106 | Eval set vs inference-table source | 07, 09 | `07-evaluation/notes.md` |
| 107 | HTML tag-based chunking + separate pipelines | 02 | `02-data-prep-chunking/notebooks/03_chunking_strategies.py` |
| 108 | HTML→text BEFORE chunking | 02 | `02-data-prep-chunking/notebooks/02_parse_html_bs4.py` |
| 109 | Multi-tool real-time bot | 06 | `06-agents-tools/notebooks/01_react_agent_rag_plus_sql.py` |
| 110 | `ai_query` + PPT for tiny volumes | 08 | `08-deployment-serving/notebooks/03_ai_query_batch.py` |

## How to drill

1. Close this file. Open the PDF. Time yourself on all 110.
2. Whenever you miss one, reopen this file, follow the link, re-read the notes/code.
3. Goal: ≥ 85% on a clean pass before booking the exam.
