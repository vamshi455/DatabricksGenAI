# Databricks notebook source
# MAGIC %md
# MAGIC # 06.01 — ReAct agent with RAG + Text-to-SQL tools (Q39, Q54, Q78, Q88, Q109)
# MAGIC
# MAGIC Canonical LangGraph/ReAct build sequence from Q88:
# MAGIC 1. Define or import the tools
# MAGIC 2. Define the agent
# MAGIC 3. Initialize with ReAct + LLM + tools

# COMMAND ----------

# MAGIC %pip install -q langgraph>=0.1.0 langchain>=0.2.0 langchain-databricks>=0.1.0 databricks-vectorsearch>=0.40
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1 — Define tools

# COMMAND ----------

from langchain_core.tools import tool
from langchain_databricks import DatabricksVectorSearch
from pyspark.sql import SparkSession

# Tool A: RAG over the Module 03 index — for unstructured knowledge (product manuals, docs)
vs = DatabricksVectorSearch(
    endpoint="genai_vs_endpoint",
    index_name="genai.silver.doc_chunks_index",
    text_column="chunk_text",
    columns=["chunk_id","chunk_text"],
)

@tool
def search_documents(query: str) -> str:
    """Search unstructured product documentation, manuals, and policies for the given query."""
    docs = vs.as_retriever(search_kwargs={"k":4}).invoke(query)
    return "\n\n".join(d.page_content for d in docs)

# Tool B: Text-to-SQL over a structured inventory table
spark.sql("CREATE SCHEMA IF NOT EXISTS genai.structured")
spark.sql("""
CREATE OR REPLACE TABLE genai.structured.inventory AS
SELECT * FROM VALUES
  ("WIDGET-3000", 142, 99.00),
  ("WIDGET-5000", 18,  199.00),
  ("GADGET-7",    0,   49.50)
  AS t(sku, on_hand, unit_price)
""")

@tool
def query_inventory(sku: str) -> str:
    """Look up inventory on-hand and price for a given SKU from the inventory Delta table."""
    row = spark.sql(f"SELECT * FROM genai.structured.inventory WHERE sku = '{sku}'").collect()
    if not row: return f"No inventory record for SKU {sku}."
    r = row[0]
    return f"SKU {r.sku}: on_hand={r.on_hand}, unit_price=${r.unit_price:.2f}"

tools = [search_documents, query_inventory]

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2 — Define the agent

# COMMAND ----------

from langchain_databricks import ChatDatabricks
from langgraph.prebuilt import create_react_agent

llm = ChatDatabricks(endpoint="databricks-dbrx-instruct", temperature=0.0)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3 — Initialize with ReAct + LLM + tools

# COMMAND ----------

agent = create_react_agent(llm, tools)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Drive the agent — it picks tools on its own

# COMMAND ----------

def ask(q):
    out = agent.invoke({"messages":[("user", q)]})
    print(f"\nQ: {q}")
    print(f"A: {out['messages'][-1].content}")

ask("How many WIDGET-3000 do we have in stock?")           # should call query_inventory
ask("What policies cover remote work?")                     # should call search_documents
ask("What's in stock for WIDGET-5000 and is there a manual?")  # should call BOTH

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why CoT alone fails this task (Q54)
# MAGIC CoT generates reasoning *inside one LLM call* with no tool access. It can't look at Delta tables or the vector index. ReAct's Thought→Action→Observation loop is what lets the LLM *consult* external truth.
