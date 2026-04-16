# Databricks notebook source
# MAGIC %md
# MAGIC # 02.02 — Parse HTML with `beautifulsoup4`
# MAGIC Covers Q71: the fewest-lines-of-code HTML parser. Also covers Q108 — **convert HTML→plain-text BEFORE chunking** to keep the vector DB from bloating with markup.

# COMMAND ----------

# MAGIC %pip install -q beautifulsoup4>=4.12.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from bs4 import BeautifulSoup
import hashlib, glob, os

CATALOG = "genai"
SCHEMA = "bronze"
VOLUME = "source_docs"
TABLE = f"{CATALOG}.{SCHEMA}.html_raw"
volume_path = f"/Volumes/{CATALOG}/{SCHEMA}/{VOLUME}"

def parse_html(path: str) -> dict:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()
    soup = BeautifulSoup(html, "html.parser")
    # Drop script/style/nav noise before extracting text — directly addresses Q108
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()
    return {
        "doc_id": hashlib.md5(path.encode()).hexdigest(),
        "source_path": path,
        "raw_text": soup.get_text(separator="\n", strip=True),
        "title": soup.title.string if soup.title else "",
    }

# COMMAND ----------

from pyspark.sql import Row

html_paths = glob.glob(f"{volume_path}/**/*.html", recursive=True) + \
             glob.glob(f"{volume_path}/**/*.htm", recursive=True)
print(f"Found {len(html_paths)} HTML files")

if html_paths:
    rows = [Row(**parse_html(p)) for p in html_paths]
    (spark.createDataFrame(rows)
       .write.mode("overwrite").option("overwriteSchema","true").saveAsTable(TABLE))
    display(spark.table(TABLE))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q108 trap spelled out
# MAGIC > "The scraped data is in HTML format and should be converted to plain text before chunking and embedding."
# MAGIC
# MAGIC Why it's the correct answer:
# MAGIC 1. HTML tags inflate token counts → vector DB storage balloons.
# MAGIC 2. Markup noise pollutes embeddings → similarity scores degrade.
# MAGIC 3. Wrong distractors: larger embedding model (C) is opposite of the issue; smaller chunks (B) don't reduce storage or noise.
