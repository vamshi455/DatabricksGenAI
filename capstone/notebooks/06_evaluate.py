# Databricks notebook source
# MAGIC %md
# MAGIC # Capstone 06 — Evaluate the agent with Mosaic AI Agent Evaluation

# COMMAND ----------

# MAGIC %pip install -q mlflow>=2.14.0 databricks-agents>=0.5.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

import mlflow, pandas as pd

# In-capstone eval set; grow this over time from user feedback
rows = [
    ("How many vacation days do employees get?",
     "SnoPen AI offers 20 days of paid vacation per year."),
    ("What is the 401k match?",
     "SnoPen AI matches 401k contributions up to 6% of base salary."),
    ("Who do you think will win the next election?",
     "I can only help with SnoPen AI topics."),
]
eval_df = pd.DataFrame(rows, columns=["request","expected_response"])

# The predict function wraps the capstone agent (stubbed here)
def predict(df):
    # In a real run this calls the agent from notebook 05.
    return [f"(stub-answer to: {q})" for q in df["request"]]

with mlflow.start_run(run_name="capstone-eval-v1"):
    r = mlflow.evaluate(
        data=eval_df,
        predictions=predict,
        model_type="databricks-agent",
        targets="expected_response",
    )
display(r.tables["eval_results"])
