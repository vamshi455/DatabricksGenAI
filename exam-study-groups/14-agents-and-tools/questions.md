# Group 14 — Agents, Tools, Feature Serving, Text-to-SQL

**Paradigm:** An agent routes the user query to **the right tool**. Real-time lookups → **Feature Serving**. Structured queries → **Text-to-SQL**. Unstructured knowledge → **RAG**. Multi-step reasoning with action → **ReAct / LangGraph**. Dynamic, adaptive prompting → **DSPy**.

```mermaid
flowchart TD
    U[User query] --> ROUTE[Orchestrator LLM<br/>ReAct agent]
    ROUTE --> T1{Real-time structured<br/>lookup e.g. live score, price,<br/>inventory, showtime}
    ROUTE --> T2{Historical data in<br/>Delta table e.g. failure rates}
    ROUTE --> T3{Unstructured docs}
    ROUTE --> T4{Web / latest news}
    T1 --> FS[Feature Serving endpoint<br/>FeatureSpec from Delta → Online Store]
    T2 --> SQL[Text-to-SQL tool]
    T3 --> RAG[RAG over vector index]
    T4 --> WEB[Web-search tool]

    SEQ[LangGraph build order]
    SEQ --> S1[1. Define or import the tools]
    SEQ --> S2[2. Define the agent]
    SEQ --> S3[3. Initialize agent with<br/>ReAct, LLM, tools]

    DSPy[Dynamic adaptation<br/>no static prompt repo] --> USE[Use DSPy framework]
    MF[Mosaic Agent Framework bug:<br/>prompt does not parse input vars] --> FIX[Add/correct prompt_template_input_vars]
```

---

## Question: 5
A Generative AI Engineer is designing an LLM-powered live sports commentary platform. The platform provides real-time updates and LLM-generated analyses for any users who would like to have live summaries, rather than reading a series of potentially outdated news articles.
Which tool below will give the platform access to real-time data for generating game analyses based on the latest game scores?

A. DatabricksIQ

B. Foundation Model APIs

C. Feature Serving

D. AutoML

**Answer: C**

---

## Question: 39
A Generative AI Engineer is creating an LLM-powered application that will need access to up-to-date news articles and stock prices.
The design requires the use of stock prices which are stored in Delta tables and finding the latest relevant news articles by searching the internet.
How should the Generative AI Engineer architect their LLM system?

A. Use an LLM to summarize the latest news articles and lookup stock tickers from the summaries to find stock prices.

B. Query the Delta table for volatile stock prices and use an LLM to generate a search query to investigate potential causes of the stock volatility.

C. Download and store news articles and stock price information in a vector store. Use a RAG architecture to retrieve and generate at runtime.

D. Create an agent with tools for SQL querying of Delta tables and web searching, provide retrieved values to an LLM for generation of response.

**Answer: D**

---

## Question: 54
A Generative AI Engineer needs to design an LLM pipeline to conduct multi-stage reasoning that leverages external tools. To be effective at this, the LLM will need to plan and adapt actions while performing complex reasoning tasks.

Which approach will do this?

A. Train the LLM to generate a single, comprehensive response without interacting with any external tools, relying solely on its pre-trained knowledge.

B. Use a Chain-of-Thought (CoT) prompting technique to guide the LLM through a series of reasoning steps, then manually input the results from external tools for the final answer.

C. Implement a framework like ReAct, which allows the LLM to generate reasoning traces and perform task-specific actions that leverage external tools if necessary.

D. Encourage the LLM to make multiple API calls in sequence without planning or structuring the calls, allowing the LLM to decide when and how to use external tools spontaneously.

**Answer: C**

---

## Question: 68
Generative AI Engineer is helping a cinema extend its website's chat bot to be able to respond to questions about specific showtimes for movies currently playing at their local theater. They already have the location of the user provided by location services to their agent, and a Delta table which is continually updated with the latest showtime information by location. They want to implement this new capability in their RAG application.

Which option will do this with the least effort and in the most performant way?

A. Create a Feature Serving Endpoint from a FeatureSpec that references an online store synced from the Delta table. Query the Feature Serving Endpoint as part of the agent logic / tool implementation.

B. Query the Delta table directly via a SQL query constructed from the user's input using a text-to-SQL LLM in the agent logic / tool implementation.

C. Set up a task in Databricks Workflows to write the information in the Delta table periodically to an external database such as MySQL and query the information from there as part of the agent logic / tool implementation.

D. Write the Delta table contents to a text column, then embed those texts using an embedding model and store these in the vector index. Look up the information based on the embedding as part of the agent logic / tool implementation.

**Answer: A**

---

## Question: 87
A Generative AI Engineer is experimenting with using parameters to configure an agent in Mosaic Agent Framework. However, they are struggling to get the agent to respond with relevant information with this configuration:

```python
config_dict = {
    "prompt_template": "You are a trivia bot. Generate a trivia question based on the user's input.",
    "prompt_template_input_vars": ["user_input"],
    "model_serving_endpoint": "databricks-dbrx-instruct",
    "llm_parameters": {"temperature": 0.01, "max_tokens": 500},
}
```

Which error is causing the problem?

A. The prompt does not parse the user's input vars

B. The prompt does not set the retriever schema

C. The prompt does not list available agents for the LLM to call

D. The prompt is not wrapped in ChatModel

**Answer: A**

---

## Question: 88
A Generative AI Engineer is using LangGraph to define multiple tools in a single agentic application. They want to enable the main orchestrator LLM to decide on its own which tools are most appropriate to call for a given prompt. To do this, they must determine the general flow of the code.

Which sequence will do this?

A. 1. Define or import the tools 2. Add tools and LLM to the agent 3. Create the ReAct agent

B. 1. Define or import the tools 2. Define the agent 3. Initialize the agent with ReAct, the LLM, and the tools

C. 1. Define the tools 2. Load each tool into a separate agent 3. Instruct the LLM to use ReAct to call the appropriate agent

D. 1. Define the tools inside the agents 2. Load the agents into the LLM 3. Instruct the LLM to use CoT reasoning to determine the appropriate agent

**Answer: B**

---

## Question: 96
A Generative AI Engineer is part of a team developing an AI-powered web analyst advisor agent. This agent will provide personalized guidance and recommendations to web development teams on how to optimize their content for better engagement and monetization. It's crucial that system be flexible and adapt its approach based on various contexts and tasks, without relying on a static repository of prompts. To fulfill these requirements for dynamic adaptation and context-dependent prompting, they need to select the correct framework that can support this.
Which framework do they select?

A. DSPy

B. LangChain

C. Llamaindex

D. Haystack

**Answer: A**

---

## Question: 109
A Generative AI Engineer is developing a real time customer support bot that can answer questions about new product features, troubleshooting issues, and inventory or future stocking questions.
Which set of tools best allows the bot to address these requirements?

A. A RAG agent for the product features and troubleshooting information, plus a Text-to-SQL agent for querying availability from the inventory and stocking database

B. Few shot learning for the product features and troubleshooting information, plus a Feature Store for retrieving availability from the inventory and stocking database

C. A retrieval agent for the product features, few shot learning for the troubleshooting information, plus Online Tables for retrieving availability from the inventory and stocking database

D. A fine tuned LLM for the product features and troubleshooting information, plus a SQL agent for querying availability from the inventory and stocking database

**Answer: A**
