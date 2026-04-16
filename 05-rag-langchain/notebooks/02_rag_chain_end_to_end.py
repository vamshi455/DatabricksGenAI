# Databricks notebook source
# MAGIC %md
# MAGIC # 05.02 — End-to-end RAG chain (Q2, Q21, Q41, Q72, Q76)
# MAGIC
# MAGIC Wires everything:
# MAGIC ```
# MAGIC query → embedding model → vector search → context-augmented prompt → response LLM
# MAGIC ```
# MAGIC Uses the index built in Module 03.

# COMMAND ----------

# MAGIC %pip install -q langchain>=0.2.0 langchain-databricks>=0.1.0 databricks-vectorsearch>=0.40
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from langchain_databricks import ChatDatabricks, DatabricksVectorSearch
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

VS_ENDPOINT = "genai_vs_endpoint"
VS_INDEX    = "genai.silver.doc_chunks_index"

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1 — retriever over Databricks Vector Search

# COMMAND ----------

vs = DatabricksVectorSearch(
    endpoint=VS_ENDPOINT,
    index_name=VS_INDEX,
    text_column="chunk_text",
    columns=["chunk_id","chunk_text","source_path"],
)
retriever = vs.as_retriever(search_kwargs={"k": 4})

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2 — prompt with a context slot

# COMMAND ----------

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a helpful assistant. Answer the user's question using ONLY the context below. "
     "If the context does not contain the answer, say so.\n\nContext:\n{context}"),
    ("user", "{question}"),
])

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3 — LLM + chain composition (canonical RAG sequence)

# COMMAND ----------

llm = ChatDatabricks(endpoint="databricks-dbrx-instruct", temperature=0.0, max_tokens=400)

def format_docs(docs):
    return "\n\n".join(f"[{d.metadata.get('source_path','?')}] {d.page_content}" for d in docs)

chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4 — ask a question

# COMMAND ----------

print(chain.invoke("How many vacation days do employees get?"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Sequence recap for Q2 / Q72 (memorize verbatim)
# MAGIC
# MAGIC 1. Ingest documents from a source
# MAGIC 2. Index the documents and save to Vector Search
# MAGIC 3. User submits queries against an LLM
# MAGIC 4. LLM retrieves relevant documents
# MAGIC 5. LLM generates a response
# MAGIC 6. Evaluate the model
# MAGIC 7. Deploy using Model Serving
