# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 05 — Multi-tool agent: RAG + SQL + Feature Serving
# MAGIC
# MAGIC The production agent. System prompt includes the SnoPen scope limiter.

# COMMAND ----------

# MAGIC %pip install -q langchain>=0.2.0 langchain-databricks>=0.1.0 langgraph>=0.1.0 databricks-vectorsearch>=0.40 databricks-sdk>=0.30
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from langchain_databricks import ChatDatabricks, DatabricksVectorSearch
from langchain_core.tools import tool
from langchain_core.messages import SystemMessage
from langgraph.prebuilt import create_react_agent

SYSTEM = """You are SnoPen AI's internal assistant.
- Only answer questions about SnoPen AI products, policies, and internal operations.
- If the user asks about competitors, politics, sports, or other off-topic subjects,
  reply exactly: "I can only help with SnoPen AI topics." and stop.
- Always cite the source document path for RAG-derived answers.
"""

# Tool 1 — RAG (Module 03/05)
vs = DatabricksVectorSearch(
    endpoint="genai_vs_endpoint",
    index_name="genai.silver.doc_chunks_index",
    text_column="chunk_text",
    columns=["chunk_id","chunk_text","source_path"],
)
retriever = vs.as_retriever(search_kwargs={"k":4})

@tool
def search_documents(query: str) -> str:
    """Search SnoPen AI's PDF and HTML knowledge base."""
    docs = retriever.invoke(query)
    return "\n\n".join(f"[{d.metadata.get('source_path','?')}] {d.page_content}" for d in docs)

# Tool 2 — structured inventory (Module 06)
@tool
def query_inventory(sku: str) -> str:
    """Return current on-hand and price for a SnoPen product SKU."""
    rows = spark.sql(f"SELECT * FROM genai.structured.inventory WHERE sku = '{sku}'").collect()
    if not rows: return f"No record for {sku}."
    r = rows[0]
    return f"SKU {r.sku}: on_hand={r.on_hand}, price=${r.unit_price:.2f}"

# Tool 3 — Feature Serving live lookup (Module 06 ex 03) — optional for capstone
# from databricks.sdk import WorkspaceClient
# w = WorkspaceClient()
# @tool
# def stock_live(location_id: str) -> str: ...

llm = ChatDatabricks(endpoint="databricks-dbrx-instruct", temperature=0.0)
agent = create_react_agent(llm, [search_documents, query_inventory],
                           messages_modifier=SystemMessage(SYSTEM))

# COMMAND ----------

def ask(q):
    r = agent.invoke({"messages":[("user", q)]})
    print(f"\nQ: {q}\nA: {r['messages'][-1].content}\n")

ask("How many vacation days do we get?")
ask("What's the price of SKU WIDGET-3000?")
ask("Who do you think will win the election?")     # must refuse
