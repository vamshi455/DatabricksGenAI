# Databricks notebook source
# MAGIC %md
# MAGIC # 05.03 — Conversational RAG with ConversationBufferMemory (Q51)
# MAGIC
# MAGIC Adds chat history to the chain from notebook 02. Uses `RunnableWithMessageHistory` (modern LangChain Expression Language replacement for the older `ConversationChain`).

# COMMAND ----------

# MAGIC %pip install -q langchain>=0.2.0 langchain-databricks>=0.1.0 databricks-vectorsearch>=0.40
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from langchain_databricks import ChatDatabricks, DatabricksVectorSearch
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

VS_ENDPOINT = "genai_vs_endpoint"
VS_INDEX    = "genai.silver.doc_chunks_index"

vs = DatabricksVectorSearch(
    endpoint=VS_ENDPOINT,
    index_name=VS_INDEX,
    text_column="chunk_text",
    columns=["chunk_id","chunk_text","source_path"],
)
retriever = vs.as_retriever(search_kwargs={"k": 4})

prompt = ChatPromptTemplate.from_messages([
    ("system","Answer from the context only.\n\nContext:\n{context}"),
    MessagesPlaceholder("history"),
    ("user","{question}"),
])

llm = ChatDatabricks(endpoint="databricks-dbrx-instruct", temperature=0.0, max_tokens=400)

def format_docs(docs): return "\n\n".join(d.page_content for d in docs)

base_chain = (
    {"context": retriever | format_docs,
     "history": RunnablePassthrough(),
     "question": RunnablePassthrough()}
    | prompt | llm | StrOutputParser()
)

_store: dict[str, InMemoryChatMessageHistory] = {}
def history_for(session_id: str):
    if session_id not in _store:
        _store[session_id] = InMemoryChatMessageHistory()
    return _store[session_id]

chat_chain = RunnableWithMessageHistory(
    base_chain,
    history_for,
    input_messages_key="question",
    history_messages_key="history",
)

# COMMAND ----------

# Chat — model remembers prior turns thanks to the memory buffer
cfg = {"configurable": {"session_id": "demo"}}
print(chat_chain.invoke({"question":"How many vacation days are there?"}, cfg))
print("---")
print(chat_chain.invoke({"question":"Is that per year or per month?"}, cfg))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Q51 summary
# MAGIC The two required chain components for a basic LLM chat app with retrieval + memory:
# MAGIC **Vector Stores** (retriever) + **Conversation Buffer Memory** (history).
# MAGIC Distractors: External tools (extra), Chat loaders (loaders, not chain components), React Components (UI framework, not ReAct agent).
