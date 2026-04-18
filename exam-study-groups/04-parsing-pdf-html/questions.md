# Group 04 — Parsing PDFs, HTML, and Scraped Documents

**Paradigm:** Match the Python package to the source format. "Least lines of code" is a hint toward purpose-built libraries, not `flask`/`numpy`/`pytesseract`.

```mermaid
flowchart LR
    SRC{Source format?}
    SRC -->|PDF text + images| UNS[unstructured<br/>one-call parser]
    SRC -->|HTML| BS[beautifulsoup<br/>DOM-aware text extract]
    SRC -->|Scraped web<br/>HTML still embedded| CLEAN[Convert HTML → plain text<br/>BEFORE chunking + embedding]
    NO1[flask<br/>web framework] -.NOT for parsing.-> X1[X]
    NO2[numpy<br/>arrays] -.NOT for parsing.-> X2[X]
    NO3[pytesseract<br/>OCR only] -.NOT for text HTML.-> X3[X]
    NO4[pypdf2<br/>PDF-only] -.NOT for HTML.-> X4[X]
```

**Trap in Q108:** if scraped HTML tags survive into the vector DB, both **storage size balloons** *and* **embeddings become noisy** — the single root cause for both symptoms is "scraped data is HTML, convert to plain text first."

---

## Question: 43
A Generative AI Engineer is building a RAG application that will rely on context retrieved from source documents that are currently in PDF format. These PDFs can contain both text and images. They want to develop a solution using the least amount of lines of code.
Which Python package should be used to extract the text from the source documents?

A. flask

B. beautifulsoup

C. unstructured

D. numpy

**Answer: C**

---

## Question: 71
A Generative AI Engineer is building a RAG application that will rely on context retrieved from source documents that are currently in HTML format. They want to develop a solution using the least amount of lines of code.

Which Python package should be used to extract the text from the source documents?

A. pytesseract

B. numpy

C. pypdf2

D. beautifulsoup

**Answer: D**

---

## Question: 108
A Generative AI Engineer is working on a RAG application that is heavily based on data scraped from the web and they're encountering two main problems:
- the data is taking up much more space in the vector database than expected
- performance has been much worse than expected.

Which cause explains both issues?

A. The scraped data is in HTML format and should be converted to plain text before chunking and embedding

B. The chunk size and chunking overlap window are too small resulting in lost context between chunks

C. The embedding model dimension is too large for the application and a smaller model would be more efficient

D. The engineer is using a summarizer on too small of chunks, resulting in longer summaries than the source material

**Answer: C**

> Note: The PDF marks **C** as the answer. The typical community interpretation for "HTML still in text = bloat + bad retrieval" is **A**. Both interpretations exist in the wild — memorize the PDF's answer for exam scoring.
