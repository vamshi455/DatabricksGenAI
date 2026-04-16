# Databricks notebook source
# MAGIC %md
# MAGIC # 06.02 — Intent router with sentiment-aware system prompt (Q44, Q57, Q78)
# MAGIC
# MAGIC Two patterns combined:
# MAGIC - **Q44/Q78**: classify intent first (`event-info` vs `purchase` vs `troubleshooting`), route to the right model/tool.
# MAGIC - **Q57**: classify sentiment first, then change the system prompt accordingly.

# COMMAND ----------

# MAGIC %pip install -q langchain>=0.2.0 langchain-databricks>=0.1.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from langchain_databricks import ChatDatabricks
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
import json

llm = ChatDatabricks(endpoint="databricks-dbrx-instruct", temperature=0.0, max_tokens=300)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1 — classify intent AND sentiment in one LLM call

# COMMAND ----------

classify_prompt = ChatPromptTemplate.from_messages([
    ("system","""Return strict JSON: {{"intent":"event-info|purchase|troubleshoot|other","sentiment":"angry|neutral|positive"}}"""),
    ("user","{q}"),
])

def classify(q: str) -> dict:
    resp = (classify_prompt | llm).invoke({"q": q}).content
    try: return json.loads(resp)
    except: return {"intent":"other","sentiment":"neutral"}

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2 — pick a system prompt based on sentiment (Q57) + route by intent (Q44)

# COMMAND ----------

def make_system_prompt(sentiment: str) -> str:
    if sentiment == "angry":
        return "You are an empathetic support agent. Acknowledge the customer's frustration before helping."
    return "You are a concise, friendly support agent."

def answer_event_info(q, sys):
    # would call search_documents tool from notebook 01 in production
    return (ChatPromptTemplate.from_messages([("system",sys),("user",q)]) | llm).invoke({}).content

def answer_purchase(q, sys):
    return "Redirecting you to the payment platform..."

def answer_troubleshoot(q, sys):
    return (ChatPromptTemplate.from_messages([
        ("system", sys + " Give a 3-step troubleshooting checklist."),
        ("user", q)]) | llm).invoke({}).content

def route(q: str) -> str:
    c = classify(q)
    sys = make_system_prompt(c["sentiment"])
    if c["intent"] == "event-info":  return answer_event_info(q, sys)
    if c["intent"] == "purchase":    return answer_purchase(q, sys)
    if c["intent"] == "troubleshoot":return answer_troubleshoot(q, sys)
    return "I can help with event info, purchases, or troubleshooting. What do you need?"

print(route("When is the next match? And why is this site so slow?!"))
print("---")
print(route("I want to buy two tickets to Saturday's game."))
print("---")
print(route("My account keeps getting locked out, I've reset my password 3 times."))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q57 answer spelled out
# MAGIC > "Create a chain which first uses an LLM to classify sentiment, then changes system prompt for the customer interaction LLM based upon the initial customer query sentiment."
# MAGIC
# MAGIC Not BERT sentiment (Q57 A — encoder-only, no generation), not RAG-over-sentiment (Q57 B — RAG doesn't store sentiment policies well), not linear regression (Q57 C — over-engineered classical ML).
