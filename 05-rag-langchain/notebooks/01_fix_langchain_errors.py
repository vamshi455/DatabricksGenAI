# Databricks notebook source
# MAGIC %md
# MAGIC # 05.01 — Fix the LangChain code errors the exam loves
# MAGIC
# MAGIC Each cell below is a BROKEN snippet the exam gives verbatim, followed by the FIX. Run each fix to prove it works.

# COMMAND ----------

# MAGIC %pip install -q langchain>=0.2.0 langchain-community>=0.2.0 langchain-core>=0.2.0 langchain-databricks>=0.1.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q13 — missing `llm=` in `LLMChain(...)`
# MAGIC BROKEN:
# MAGIC ```python
# MAGIC prompt = PromptTemplate(input_variables=["adjective"], template="Tell me a {adjective} joke")
# MAGIC llm = LLMChain(prompt=prompt)                 # <-- missing llm=
# MAGIC llm.generate([{"adjective":"funny"}])
# MAGIC ```

# COMMAND ----------

from langchain_core.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_databricks import ChatDatabricks

prompt = PromptTemplate(
    input_variables=["adjective"],
    template="Tell me a {adjective} joke",
)
llm_model = ChatDatabricks(endpoint="databricks-dbrx-instruct", temperature=0.7)
chain = LLMChain(llm=llm_model, prompt=prompt)        # ✅ fix: llm= was missing
result = chain.generate([{"adjective":"funny"}])
print(result.generations[0][0].text)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q81 — missing `template=` in `PromptTemplate(...)`
# MAGIC BROKEN:
# MAGIC ```python
# MAGIC prompt_template = PromptTemplate(input_variables=["document_input"])   # <-- no template
# MAGIC completed_prompt = prompt_template.format(document_input=document_input)
# MAGIC ```

# COMMAND ----------

template_text = """You are an automated archeological assistant helping identify documents relevant to ancient Egypt.
If the document is relevant return "relevant", else return "irrelevant" with no additional text.
Document:" {document_input}"
Response:
"""
prompt_template = PromptTemplate(
    template=template_text,                            # ✅ fix
    input_variables=["document_input"],
)
print(prompt_template.format(document_input="The Rosetta Stone was discovered in 1799."))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q11 — best library for multi-step LLM workflow
# MAGIC Answer: **LangChain** (not Pandas/TensorFlow/PySpark). Proof: we're literally using it in this notebook.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q51 — basic chat+retrieval+memory chain requires…

# COMMAND ----------

from langchain.memory import ConversationBufferMemory
# Vector store import (example — the real one uses Databricks VectorSearch in notebook 02)
# from langchain_databricks import DatabricksVectorSearch

mem = ConversationBufferMemory(return_messages=True, memory_key="chat_history")
mem.save_context({"input":"hi"}, {"output":"hello!"})
print(mem.load_memory_variables({}))
# The required TWO components per Q51: Vector Stores + Conversation Buffer Memory.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q82 — why use prompt chaining
# MAGIC Correct explanation (memorize):
# MAGIC > It allows you to break down complex tasks into multiple independent subtasks. This enables the assistant to generate more comprehensive and accurate responses.
# MAGIC
# MAGIC Not: latency improvement, token cost reduction, or reuse of prompt text.
