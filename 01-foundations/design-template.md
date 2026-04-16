# Solution Design Template

Fill out this template **before** opening any notebook. If a section is blank, you don't have enough information to start coding.

---

## 1. Business requirement (1 sentence)

> e.g., "SnoPen AI employees need an assistant that answers internal-policy questions and looks up product specs from our internal databases, without leaking info about competitors or off-topic subjects."

_Your answer:_

---

## 2. Input / Output / Task / Data sources

| | Value |
|---|---|
| **Input** (what the user gives) | |
| **Output** (what the system returns + format) | |
| **Task** (one verb) | |
| **Data sources** (name + why this one helps) | |

---

## 3. Architecture choice

Pick one and justify in one line:

- [ ] Prompt-only
- [ ] RAG over vector index
- [ ] Text-to-SQL agent
- [ ] Feature Serving / table lookup tool
- [ ] Multi-tool agent (list tools below)
- [ ] Fine-tune (justify why prompt/RAG can't do it)

**Justification:**

**If multi-tool agent, list tools:**
1. ...
2. ...

---

## 4. Model selection

| Dimension | Choice | Why |
|---|---|---|
| Base LLM | | |
| Embedding model | | |
| Context-length needed | | |
| Hosting (FM API PPT / PT / External / Self-hosted) | | |
| Licensing check (open / proprietary / consented) | | |

---

## 5. Guardrails required

- [ ] Topic scope limiter (system prompt)
- [ ] Input safety filter
- [ ] Output safety filter (Llama Guard / Mosaic AI Gateway)
- [ ] PII redaction
- [ ] Rate limit on endpoint
- [ ] Manual review queue

**Notes:**

---

## 6. Evaluation plan

| What we measure | How | Pass threshold |
|---|---|---|
| Retrieval | NDCG@k or `chunk_relevance` judge | |
| Generation | `correctness` + `groundedness` judges | |
| Task-specific | (BLEU for translation, exact match for extraction…) | |
| Production metric to monitor | (latency, throughput, factual accuracy, diversity) | |

---

## 7. Deployment shape

- Endpoint type: `PPT` / `PT` / `External Models`
- Expected QPS:
- Cross-workspace sharing needed? (Y/N — if Y, log directly to Unity Catalog)
- Inference table enabled? (should be Y)

---

## 8. Risks / things-I-might-be-getting-wrong

(Force yourself to write at least two. Most exam questions punish over-confidence.)

1.
2.
