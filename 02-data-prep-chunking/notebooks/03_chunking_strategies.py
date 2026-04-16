# Databricks notebook source
# MAGIC %md
# MAGIC # 02.03 — Chunking strategies side-by-side
# MAGIC
# MAGIC Implements and compares the five strategies the exam tests. Each function takes raw text → returns `list[dict]` with `chunk_text` and optional `metadata`.
# MAGIC
# MAGIC | # | Strategy | Primary exam Q |
# MAGIC |---|---|---|
# MAGIC | 1 | Fixed-size with overlap | baseline for Q1 |
# MAGIC | 2 | Hierarchical by header | Q95 |
# MAGIC | 3 | Windowed summarization (RAPTOR-lite) | Q85 |
# MAGIC | 4 | Metadata-aware (header prefix) | Q59 |
# MAGIC | 5 | HTML structure-preserving | Q107 |

# COMMAND ----------

# MAGIC %pip install -q tiktoken beautifulsoup4
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

import re, tiktoken
from typing import List, Dict

enc = tiktoken.get_encoding("cl100k_base")
def n_tokens(s: str) -> int: return len(enc.encode(s))

SAMPLE = """# Section 1: Introduction
The company was founded in 1992. It produces industrial widgets.

## 1.1 Early years
Early widgets were made of brass.

## 1.2 Modern era
Since 2015, widgets use composite polymers.

# Section 2: Safety
Always wear goggles. Never operate near water.

## 2.1 Emergency procedures
Call 911. Activate shutoff valve B.
""" * 5  # pad for realistic chunking

# COMMAND ----------

# MAGIC %md
# MAGIC ## Strategy 1 — Fixed-size with overlap (baseline)

# COMMAND ----------

def fixed_chunks(text: str, size: int = 200, overlap: int = 30) -> List[Dict]:
    toks = enc.encode(text)
    chunks, i = [], 0
    while i < len(toks):
        window = toks[i:i+size]
        chunks.append({"chunk_text": enc.decode(window), "metadata": {"strategy": "fixed"}})
        i += size - overlap
    return chunks

c1 = fixed_chunks(SAMPLE)
print(f"fixed → {len(c1)} chunks, avg tokens={sum(n_tokens(c['chunk_text']) for c in c1)/len(c1):.0f}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Strategy 2 — Hierarchical by header (Q95 ✅)
# MAGIC Fixes the "fragmented responses that miss critical context" problem. The header becomes a structural break so each chunk is semantically coherent.

# COMMAND ----------

def hierarchical_chunks(text: str) -> List[Dict]:
    # split on markdown headers (works for docs with consistent structure)
    parts = re.split(r"(?m)^(#{1,3} .+)$", text)
    chunks, current_path = [], []
    for part in parts:
        if not part.strip(): continue
        m = re.match(r"^(#+)\s+(.*)$", part.strip())
        if m:
            level = len(m.group(1))
            current_path = current_path[:level-1] + [m.group(2)]
        else:
            chunks.append({
                "chunk_text": part.strip(),
                "metadata": {"strategy": "hierarchical", "header_path": " > ".join(current_path)}
            })
    return chunks

c2 = hierarchical_chunks(SAMPLE)
for c in c2[:3]: print(c["metadata"]["header_path"], "→", c["chunk_text"][:60])

# COMMAND ----------

# MAGIC %md
# MAGIC ## Strategy 3 — Windowed summarization / RAPTOR-lite (Q85 ✅)
# MAGIC For long continuous narrative (legal cases) where temporal continuity matters. We produce overlapping windows and *also* a rolling summary of each window's prior context.

# COMMAND ----------

def windowed_summary_chunks(text: str, window: int = 300, overlap: int = 100) -> List[Dict]:
    toks = enc.encode(text)
    chunks, i, prior_summary = [], 0, ""
    while i < len(toks):
        w = enc.decode(toks[i:i+window])
        chunks.append({
            "chunk_text": w,
            "metadata": {"strategy": "windowed", "prior_context": prior_summary[:200]}
        })
        # cheap "summary" stand-in for the exam concept: first sentence of the window.
        # in production this would be an LLM call
        prior_summary = (prior_summary + " " + w.split(".")[0])[-400:]
        i += window - overlap
    return chunks

c3 = windowed_summary_chunks(SAMPLE)
print(f"windowed → {len(c3)} chunks with prior_context metadata")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Strategy 4 — Metadata-aware header prefix (Q59 ✅)
# MAGIC The exam's correct fix for fragmented structured-HR docs: prefix each chunk with its section header so the *embedding* captures the structural context. Combine with a larger chunk size (Q59 D).

# COMMAND ----------

def header_prefix_chunks(text: str) -> List[Dict]:
    out = []
    for c in hierarchical_chunks(text):
        prefix = c["metadata"]["header_path"]
        out.append({
            "chunk_text": f"[{prefix}]\n{c['chunk_text']}",
            "metadata": {"strategy": "header_prefix", "header_path": prefix}
        })
    return out

c4 = header_prefix_chunks(SAMPLE)
print(c4[0]["chunk_text"][:150])

# COMMAND ----------

# MAGIC %md
# MAGIC ## Strategy 5 — HTML tag-based structure preserving (Q107 ✅)
# MAGIC Separate embedding pipelines for tabular vs textual content, keyed by the HTML element type.

# COMMAND ----------

from bs4 import BeautifulSoup

SAMPLE_HTML = """
<html><body>
<h2>Widget 3000</h2>
<p>Durable industrial widget.</p>
<table><tr><th>Price</th><td>$99</td></tr><tr><th>SKU</th><td>W3K</td></tr></table>
<h2>Widget 5000</h2>
<p>Premium widget with composite body.</p>
<table><tr><th>Price</th><td>$199</td></tr><tr><th>SKU</th><td>W5K</td></tr></table>
</body></html>
"""

def html_structure_chunks(html: str) -> List[Dict]:
    soup = BeautifulSoup(html, "html.parser")
    chunks, section = [], None
    for el in soup.body.children:
        if getattr(el, "name", None) in ("h1","h2","h3"):
            section = el.get_text(strip=True)
        elif getattr(el, "name", None) == "p":
            chunks.append({"chunk_text": el.get_text(strip=True),
                           "metadata": {"strategy":"html","section":section,"kind":"text"}})
        elif getattr(el, "name", None) == "table":
            rows = [" | ".join(td.get_text(strip=True) for td in tr.find_all(["th","td"]))
                    for tr in el.find_all("tr")]
            chunks.append({"chunk_text": "\n".join(rows),
                           "metadata": {"strategy":"html","section":section,"kind":"table"}})
    return chunks

c5 = html_structure_chunks(SAMPLE_HTML)
for c in c5: print(c["metadata"], "→", c["chunk_text"][:60])

# COMMAND ----------

# MAGIC %md
# MAGIC ## Side-by-side summary

# COMMAND ----------

for name, chunks in [("fixed",c1),("hierarchical",c2),("windowed",c3),("header_prefix",c4),("html",c5)]:
    print(f"{name:15s} → {len(chunks):3d} chunks | avg tokens = {sum(n_tokens(c['chunk_text']) for c in chunks)/max(len(chunks),1):.0f}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Which to pick — decision table
# MAGIC
# MAGIC | Symptom in retrieval | Use this strategy |
# MAGIC |---|---|
# MAGIC | Fragmented answers, structured docs (API specs, product manuals) | **Hierarchical by header** (Q95) |
# MAGIC | Legal/narrative docs with temporal context | **Windowed summarization** (Q85) |
# MAGIC | Incomplete retrieval on structured HR-style docs | **Header prefix + larger chunks** (Q59) |
# MAGIC | Mixed HTML with tables and prose | **HTML tag-based** (Q107) |
# MAGIC | Vector DB bloated from scraped web data | **Strip HTML to text** first (Q108) then chunk |
