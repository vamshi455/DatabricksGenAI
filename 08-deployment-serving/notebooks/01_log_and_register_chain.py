# Databricks notebook source
# MAGIC %md
# MAGIC # 08.01 — Log a RAG chain, register to UC, deploy (Q36, Q66, Q103)
# MAGIC
# MAGIC End-to-end: the Module 05 chain becomes a production endpoint.

# COMMAND ----------

# MAGIC %pip install -q mlflow>=2.14.0 databricks-agents>=0.5.0 langchain-databricks>=0.1.0 databricks-vectorsearch>=0.40
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

import mlflow
from mlflow.models import resources as mr
mlflow.set_registry_uri("databricks-uc")

REG_NAME = "genai.gold.rag_chain"

# Write the chain as a standalone notebook/script that MLflow will log as code
chain_py = """
import mlflow
from langchain_databricks import ChatDatabricks, DatabricksVectorSearch
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

vs = DatabricksVectorSearch(
    endpoint="genai_vs_endpoint",
    index_name="genai.silver.doc_chunks_index",
    text_column="chunk_text",
    columns=["chunk_id","chunk_text","source_path"],
)
retriever = vs.as_retriever(search_kwargs={"k":4})

prompt = ChatPromptTemplate.from_messages([
    ("system","Answer from context only.\\n\\nContext:\\n{context}"),
    ("user","{question}"),
])
llm = ChatDatabricks(endpoint="databricks-dbrx-instruct", temperature=0.0)

def _fmt(docs): return "\\n\\n".join(d.page_content for d in docs)

chain = ({"context": retriever | _fmt, "question": RunnablePassthrough()}
         | prompt | llm | StrOutputParser())

mlflow.models.set_model(chain)
"""

import os
os.makedirs("/tmp/chain_src", exist_ok=True)
with open("/tmp/chain_src/chain.py","w") as f: f.write(chain_py)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Log with resources=[...] so VS + FM endpoints are callable from the served model (Q103)

# COMMAND ----------

resources = [
    mr.DatabricksVectorSearchIndex(index_name="genai.silver.doc_chunks_index"),
    mr.DatabricksServingEndpoint(endpoint_name="databricks-dbrx-instruct"),
    mr.DatabricksServingEndpoint(endpoint_name="databricks-gte-large-en"),
]

with mlflow.start_run(run_name="rag-chain-v1"):
    info = mlflow.langchain.log_model(
        lc_model="/tmp/chain_src/chain.py",
        artifact_path="chain",
        registered_model_name=REG_NAME,
        resources=resources,
        input_example={"question": "How many vacation days?"},
        example_no_conversion=True,
    )
print("Logged to:", info.model_uri)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Deploy the UC-registered model to a serving endpoint

# COMMAND ----------

from databricks import agents
deployment = agents.deploy(
    model_name=REG_NAME,
    model_version=info.registered_model_version,
    scale_to_zero=True,
)
print("Endpoint:", deployment.endpoint_name)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Cross-workspace sharing (Q66)
# MAGIC The model is registered to Unity Catalog, so sharing is a one-liner:
# MAGIC
# MAGIC ```sql
# MAGIC GRANT EXECUTE ON MODEL genai.gold.rag_chain TO `dev-workspace-users`;
# MAGIC ```
# MAGIC
# MAGIC Dev workspace runs:
# MAGIC ```python
# MAGIC mlflow.pyfunc.load_model(f"models:/{REG_NAME}@champion")
# MAGIC ```
# MAGIC
# MAGIC No duplicate training pipeline, no export/import, no external registry.
