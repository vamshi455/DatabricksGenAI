# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 07 — Log, register, deploy (Q36 + Q103)

# COMMAND ----------

# MAGIC %pip install -q mlflow>=2.14.0 databricks-agents>=0.5.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

import mlflow
from mlflow.models import resources as mr
mlflow.set_registry_uri("databricks-uc")

REG_NAME = "genai.gold.snopen_assistant"

resources = [
    mr.DatabricksVectorSearchIndex(index_name="genai.silver.doc_chunks_index"),
    mr.DatabricksServingEndpoint(endpoint_name="databricks-dbrx-instruct"),
    mr.DatabricksServingEndpoint(endpoint_name="databricks-gte-large-en"),
    mr.DatabricksTable(table_name="genai.structured.inventory"),
]

# Point at the capstone's chain script (see notebook 05 for content)
with mlflow.start_run(run_name="snopen-assistant"):
    info = mlflow.langchain.log_model(
        lc_model="./05_chain_with_tools.py",
        artifact_path="chain",
        registered_model_name=REG_NAME,
        resources=resources,
        input_example={"messages":[{"role":"user","content":"How many vacation days?"}]},
    )

from databricks import agents
dep = agents.deploy(model_name=REG_NAME, model_version=info.registered_model_version,
                    scale_to_zero=True)
print("Endpoint:", dep.endpoint_name)
