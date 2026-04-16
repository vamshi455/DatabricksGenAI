# Databricks notebook source
# MAGIC %md
# MAGIC # 04.03 — Preprocess prompts with an MLflow PyFunc wrapper (Q27)
# MAGIC
# MAGIC When you need Python to run *before* the LLM — PII redaction, context injection, safe-mode toggles — wrap the chain in an MLflow PyFunc model. The exam's correct answer across Q27 is exactly this.

# COMMAND ----------

# MAGIC %pip install -q mlflow>=2.14.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

import mlflow, re
from mlflow.models import infer_signature
from mlflow.pyfunc import PythonModel
from mlflow.deployments import get_deploy_client

client = get_deploy_client("databricks")

class PreprocessingLLM(PythonModel):
    """Preprocess user input (redact PII, trim) before calling the LLM."""

    def load_context(self, context):
        self.endpoint = "databricks-dbrx-instruct"
        self.pii_re = re.compile(r"\b[\w\.-]+@[\w\.-]+\b|\b\d{3}-\d{2}-\d{4}\b")

    def _preprocess(self, user_text: str) -> str:
        return self.pii_re.sub("[REDACTED]", user_text)[:2000]

    def predict(self, context, model_input, params=None):
        out = []
        for row in model_input.to_dict(orient="records"):
            safe = self._preprocess(row["user_text"])
            r = get_deploy_client("databricks").predict(
                endpoint=self.endpoint,
                inputs={"messages":[{"role":"user","content":safe}],
                        "temperature":0.0, "max_tokens":300},
            )
            out.append(r["choices"][0]["message"]["content"])
        return out

# COMMAND ----------

import pandas as pd
mlflow.set_registry_uri("databricks-uc")
REG_NAME = "genai.gold.preprocessing_llm"

input_example = pd.DataFrame({"user_text": ["hi my email is foo@bar.com, summarize widgets"]})

with mlflow.start_run():
    info = mlflow.pyfunc.log_model(
        artifact_path="model",
        python_model=PreprocessingLLM(),
        input_example=input_example,
        registered_model_name=REG_NAME,
    )
print(info.model_uri)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why the exam picks this over the alternatives (Q27)
# MAGIC
# MAGIC | Distractor | Problem |
# MAGIC |---|---|
# MAGIC | Modify the LLM's internal architecture to include preprocessing | You can't edit a served foundation model |
# MAGIC | Don't preprocess — LLM wasn't trained on preprocessed prompts | Wrong; preprocessing is routine and widely used |
# MAGIC | Postprocess only | Reactive; PII already leaks to the LLM |
# MAGIC | **Write an MLflow PyFunc that preprocesses prompts** | **Correct — portable, versioned, servable** |
