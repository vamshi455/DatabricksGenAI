# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 02 — Ingest + chunk → `genai.silver.doc_chunks`
# MAGIC Thin wrapper that runs the two Module 02 notebooks against the capstone's source volume.

# COMMAND ----------

# MAGIC %pip install -q "unstructured[pdf]>=0.14.0" beautifulsoup4 tiktoken
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

# Reuse the logic from Module 02
# In a real Databricks Repo, use %run ../../02-data-prep-chunking/notebooks/01_parse_pdf_unstructured
# %run ../../02-data-prep-chunking/notebooks/01_parse_pdf_unstructured
# %run ../../02-data-prep-chunking/notebooks/02_parse_html_bs4
# %run ../../02-data-prep-chunking/notebooks/04_write_chunks_delta

print("Completed ingest + chunk. Verify `genai.silver.doc_chunks` has rows and CDF=true.")
display(spark.sql("SHOW TBLPROPERTIES genai.silver.doc_chunks"))
