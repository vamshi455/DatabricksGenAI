# Module 02 — Data Prep, Parsing & Chunking

## Why this module exists
About 15% of exam questions are "retrieval is bad → what's the fix?" and the answer is almost always **chunking or metadata**, not the LLM. This module implements every chunking strategy the exam mentions so you can pick the right one by shape of the data.

---

## Parsers (pick by file type)

| Source | Library | Why | Q# |
|---|---|---|---|
| PDF (text + tables + images) | `unstructured` | fewest lines of code, handles all PDF content | Q43 |
| HTML | `beautifulsoup4` | fewest lines of code | Q71 |
| OCR / scanned PDF | `pytesseract` | only when text layer missing | — |
| Plain text | built-in | — | — |

**Trap**: `flask`, `numpy`, `pypdf2` are not parsers — they show up as distractors.

---

## Writing chunks to Delta for Vector Search

The target shape for a Vector Search Delta Sync source is strict (Q34, Q52, Q104):

1. **One chunk per row** (flatten — don't store arrays of chunks per doc).
2. **A unique ID column** (usually per chunk, not per document).
3. **Change Data Feed (CDF) enabled** on the Delta table.
4. **Embedding column** either precomputed (self-managed) or omitted (managed — let VS compute it).

Wrong shapes the exam tests:
- Storing each chunk as a JSON file in Unity Catalog Volume (Q34 D) — you lose SQL and CDF.
- Using the original filename as the unique ID (Q52 C) — collides across chunks.
- Precomputed embeddings + `sync_mode = Triggered` without CDF enabled → index creation **fails** (Q104 A — CDF must be enabled).

---

## Chunking strategies — what to use when

| Strategy | Best for | Exam Q# |
|---|---|---|
| Fixed-size + overlap | Uniform text, fast baseline | Q95 (wrong answer) |
| Recursive character | Generic text with natural separators | Q107 C (wrong — too generic) |
| **Hierarchical by header** | Docs with consistent structure (API docs, product manuals) — fixes **fragmented responses** | **Q95 ✅**, Q85 option B wrong for legal |
| **Windowed summarization / RAPTOR** | Very long continuous narrative where temporal/contextual continuity matters (legal case law) | **Q85 ✅** |
| **Metadata-aware (header prefix, date, topic)** | Short-chunk retrieval loses context, or you need filtering by date/topic | **Q59 ✅**, **Q74 ✅** |
| **Structure-preserving (HTML tag-based, separate pipelines for text vs tables)** | Semi-structured HTML with product pages / tabular data | **Q107 ✅** |
| **Convert HTML→plain-text BEFORE chunking** | Scraped web data — HTML tags bloat embeddings and hurt quality | **Q108 ✅** |

---

## Key rules learned from wrong answers

- **Matching chunk size to model context window is a red herring** (Q84 A): you're not trying to fill the context, you're trying to retrieve the right *small* chunk.
- **Increasing overlap rarely fixes fragmented responses** (Q95 D): the structural fix (hierarchical / semantic) dominates.
- **Fine-tuning the response LLM** is almost never the right fix for retrieval problems (Q94 A, Q59 E partial credit at best).
- **Adding section headers as prefix to chunks** materially improves retrieval on structured docs (Q59 A ✅).

---

## Multi-modal: images / diagrams in PDFs (Q98)

Two valid options, both tested:

| Option | Pros | Cons |
|---|---|---|
| Caption the image with a vision model → embed captions with a text embedding model | Simpler pipeline, works with Delta Sync | Caption accuracy is a ceiling on retrieval |
| CLIP (shared text+image embedding space) | Directly captures visual info | More expensive infra, not natively Delta-Sync-friendly |

Exam-correct summary (Q98 A): **text-caption path is simpler but caption-accuracy bound; CLIP is flexible on modality but infra-heavy.**

---

## Deliverables

1. `notebooks/01_parse_pdf_unstructured.py` — extract text + tables from PDFs
2. `notebooks/02_parse_html_bs4.py` — extract text from HTML
3. `notebooks/03_chunking_strategies.py` — 5 strategies side-by-side on the same doc
4. `notebooks/04_write_chunks_delta.py` — correctly shaped Delta silver table with CDF

Produces tables: `genai.bronze.docs_raw` and `genai.silver.doc_chunks`.
