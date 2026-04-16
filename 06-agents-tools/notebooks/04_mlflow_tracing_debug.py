# Databricks notebook source
# MAGIC %md
# MAGIC # 06.04 — MLflow Tracing to debug agents (Q86)
# MAGIC
# MAGIC `mlflow.evaluate` measures *output quality* — it doesn't tell you which tool call inside a multi-step agent failed. For that, the answer is **MLflow Tracing** (Q86 A ✅).

# COMMAND ----------

# MAGIC %pip install -q mlflow>=2.14.0 langgraph>=0.1.0 langchain-databricks>=0.1.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

import mlflow
mlflow.langchain.autolog()          # <-- the one line that enables tracing

# COMMAND ----------

# Reuse the agent from notebook 01
from langchain_core.tools import tool
from langchain_databricks import ChatDatabricks
from langgraph.prebuilt import create_react_agent

@tool
def flaky_tool(x: str) -> str:
    """A tool that raises half the time to demonstrate trace-level debugging."""
    if len(x) % 2 == 0:
        raise RuntimeError(f"simulated failure on input {x!r}")
    return f"processed {x}"

agent = create_react_agent(ChatDatabricks(endpoint="databricks-dbrx-instruct"), [flaky_tool])

with mlflow.start_run(run_name="agent-trace-demo"):
    try:
        out = agent.invoke({"messages":[("user","process 'hello world'")]})
        print(out["messages"][-1].content)
    except Exception as e:
        print(f"Agent errored, check MLflow trace: {e}")

# COMMAND ----------

# MAGIC %md
# MAGIC Open the Experiment in the MLflow UI → Traces tab. You will see:
# MAGIC - the LLM's Thought
# MAGIC - the tool invocation (input + output/error)
# MAGIC - total step latency
# MAGIC
# MAGIC That's exactly what Q86 describes, and it's the *only* choice that gives you per-step visibility. The distractors:
# MAGIC - `mlflow.evaluate` (Q86 B): measures output quality, not execution
# MAGIC - custom structured logging (Q86 C): reinvents tracing by hand
# MAGIC - decomposing the agent (Q86 D): loses the agent's behavior being debugged

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q87 — config mistake that stops the prompt from seeing user input
# MAGIC
# MAGIC ```python
# MAGIC config_dict = {
# MAGIC   "prompt_template": "You are a trivia bot. Generate a trivia question based on the user's input.",
# MAGIC   "prompt_template_input_vars": ["user_input"],     # declared
# MAGIC   "model_serving_endpoint": "databricks-dbrx-instruct",
# MAGIC   "llm_parameters": {"temperature": 0.01, "max_tokens": 500},
# MAGIC }
# MAGIC ```
# MAGIC `prompt_template` never interpolates `{user_input}`. Fix:
# MAGIC
# MAGIC ```python
# MAGIC "prompt_template": "You are a trivia bot. Generate a trivia question based on: {user_input}",
# MAGIC ```
