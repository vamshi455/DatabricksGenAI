# Databricks notebook source
# MAGIC %md
# MAGIC # 07.02 — `mlflow.evaluate(model_type="databricks-agent")` on the RAG chain (Q35, Q80)
# MAGIC
# MAGIC The **right-shaped** evaluation: runs retrieval metrics AND generation metrics on a curated eval set.

# COMMAND ----------

# MAGIC %pip install -q mlflow>=2.14.0 databricks-agents>=0.5.0 langchain-databricks>=0.1.0 databricks-vectorsearch>=0.40
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

import mlflow, pandas as pd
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
    ("system","Answer from context only.\n\nContext:\n{context}"),
    ("user","{question}"),
])
llm = ChatDatabricks(endpoint="databricks-dbrx-instruct", temperature=0.0)

def format_docs(docs): return "\n\n".join(d.page_content for d in docs)

chain = ({"context": retriever | format_docs, "question": RunnablePassthrough()}
         | prompt | llm | StrOutputParser())

# Wrap as a predict function that takes the eval set's `request` column
def predict(model_input: pd.DataFrame) -> list[str]:
    return [chain.invoke(q) for q in model_input["request"]]

# COMMAND ----------

eval_df = spark.table("genai.gold.eval_set").toPandas()

with mlflow.start_run(run_name="rag-eval-v1"):
    results = mlflow.evaluate(
        data=eval_df,
        predictions=predict,          # callable — MLflow runs it per row
        model_type="databricks-agent",
        targets="expected_response",
    )

display(results.tables["eval_results"])

# COMMAND ----------

# MAGIC %md
# MAGIC ## What we get for free
# MAGIC - `correctness` & `context_sufficiency` (because we supplied `expected_response`)
# MAGIC - `groundedness`, `relevance_to_query`, `chunk_relevance`, `safety`
# MAGIC - Retrieval quality if `expected_retrieved_context` is populated
# MAGIC
# MAGIC Exam framing:
# MAGIC > "Curate a dataset that can test retrieval and generation components separately. Use MLflow's built-in evaluation metrics to perform the evaluation." (Q35 ✅ / Q80 ✅)
