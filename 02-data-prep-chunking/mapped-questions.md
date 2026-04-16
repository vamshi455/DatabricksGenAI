# Module 02 — Mapped Practice Questions

| Q# | Drill | Proof in code |
|---|---|---|
| Q1  | Chunking experiment methodology (metric + LLM-as-judge) | notes.md strategy table + Module 07 re-drills eval |
| Q34 | One chunk per row, unique ID, Delta sink | `04_write_chunks_delta.py` — `explode` + `uuid()` |
| Q43 | PDF parser = `unstructured` | `01_parse_pdf_unstructured.py` |
| Q52 | Flatten + unique ID + output Delta | `04_write_chunks_delta.py` |
| Q59 | Section header as prefix + larger chunk size | `03_chunking_strategies.py` → strategy 4 |
| Q71 | HTML parser = `beautifulsoup` | `02_parse_html_bs4.py` |
| Q74 | Metadata columns for date/topic filtering | `03_chunking_strategies.py` strategy 4; Module 03 uses them |
| Q84 | Discard: matching chunk size to context window | notes.md "Key rules" |
| Q85 | Windowed summarization for legal cases | `03_chunking_strategies.py` → strategy 3 |
| Q95 | Hierarchical by header fixes fragmented responses | `03_chunking_strategies.py` → strategy 2 |
| Q98 | Image captioning vs CLIP tradeoffs | notes.md "Multi-modal" |
| Q104| CDF must be enabled for Delta Sync index | `04_write_chunks_delta.py` — `delta.enableChangeDataFeed=true` |
| Q107| HTML tag-based with separate text/table pipelines | `03_chunking_strategies.py` → strategy 5 |
| Q108| Convert HTML → text *before* chunking | `02_parse_html_bs4.py` + notes.md |

**Self-test**: close and answer all 14.
