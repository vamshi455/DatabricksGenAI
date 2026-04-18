# Group 01 — Solution Design & Input/Output Decomposition

**Paradigm:** Before writing a single line of code, decompose the business requirement into **Input → Output → Task → Data sources**. Most wrong answers in this family are "technically works, but wrong shape for the requirement."

```mermaid
flowchart LR
    B[Business Requirement] --> I[Input<br/>chat log? email? review?]
    I --> O[Output<br/>JSON? label? button? long answer?]
    O --> T[Task<br/>summarize / classify / extract / retrieve+answer / route / reason+act]
    T --> DS{Company-specific knowledge?}
    DS -->|No| PE[Prompt engineering<br/>or fine-tune for tone]
    DS -->|Yes, unstructured| RAG[RAG over vector index]
    DS -->|Yes, structured| SQL[Text-to-SQL agent]
    DS -->|Yes, real-time| FS[Feature Serving / tool call]
    T --> MT{Multiple capabilities?}
    MT -->|Yes| AG[Agent with tools / routing]
    MT -->|No| Chain[Single chain]
```

**Key rule:** a data source is only worth including if it **changes the answer**. Correlated data that does not contain the answer (e.g. resolution *time* vs resolution *content*) is a distractor.

---

## Question: 4
A Generative AI Engineer is building a Generative AI system that suggests the best matched employee team member to newly scoped projects. The team member is selected from a very large team. The match should be based upon project date availability and how well their employee profile matches the project scope. Both the employee profile and project scope are unstructured text.
How should the Generative AI Engineer architect their system?

A. Create a tool for finding available team members given project dates. Embed all project scopes into a vector store, perform a retrieval using team member profiles to find the best team member.

B. Create a tool for finding team member availability given project dates, and another tool that uses an LLM to extract keywords from project scopes. Iterate through available team members' profiles and perform keyword matching to find the best available team member.

C. Create a tool to find available team members given project dates. Create a second tool that can calculate a similarity score for a combination of team member profile and the project scope. Iterate through the team members and rank by best score to select a team member.

D. Create a tool for finding available team members given project dates. Embed team profiles into a vector store and use the project scope and filtering to perform retrieval to find the available best matched team members.

**Answer: D**

---

## Question: 20
A Generative AI Engineer is creating an agent-based LLM system for their favorite monster truck team. The system can answer text based questions about the monster truck team, lookup event dates via an API call, or query tables on the team's latest standings.
How could the Generative AI Engineer best design these capabilities into their system?

A. Ingest PDF documents about the monster truck team into a vector store and query it in a RAG architecture.

B. Write a system prompt for the agent listing available tools and bundle it into an agent system that runs a number of calls to solve a query.

C. Instruct the LLM to respond with "RAG", "API", or "TABLE" depending on the query, then use text parsing and conditional statements to resolve the query.

D. Build a system prompt with all possible event dates and table information in the system prompt. Use a RAG architecture to lookup generic text questions and otherwise leverage the information in the system prompt.

**Answer: B**

---

## Question: 21
A Generative AI Engineer has been asked to design an LLM-based application that accomplishes the following business objective: answer employee HR questions using HR PDF documentation.
Which set of high level tasks should the Generative AI Engineer's system perform?

A. Calculate averaged embeddings for each HR document, compare embeddings to user query to find the best document. Pass the best document with the user query into an LLM with a large context window to generate a response to the employee.

B. Use an LLM to summarize HR documentation. Provide summaries of documentation and user query into an LLM with a large context window to generate a response to the user.

C. Create an interaction matrix of historical employee questions and HR documentation. Use ALS to factorize the matrix and create embeddings. Calculate the embeddings of new queries and use them to find the best HR documentation. Use an LLM to generate a response to the employee question based upon the documentation retrieved.

D. Split HR documentation into chunks and embed into a vector store. Use the employee question to retrieve best matched chunks of documentation, and use the LLM to generate a response to the employee based upon the documentation retrieved.

**Answer: D**

---

## Question: 26
A Generative AI Engineer wants to build an LLM-based solution to help a restaurant improve its online customer experience with bookings by automatically handling common customer inquiries. The goal of the solution is to minimize escalations to human intervention and phone calls while maintaining a personalized interaction. To design the solution, the Generative AI Engineer needs to define the input data to the LLM and the task it should perform.
Which input/output pair will support their goal?

A. Input: Online chat logs; Output: Group the chat logs by users, followed by summarizing each user's interactions

B. Input: Online chat logs; Output: Buttons that represent choices for booking details

C. Input: Customer reviews; Output: Classify review sentiment

D. Input: Online chat logs; Output: Cancellation options

**Answer: B**

---

## Question: 44
A Generative AI Engineer received the following business requirements for an external chatbot.
The chatbot needs to know what types of questions the user asks and routes to appropriate models to answer the questions. For example, the user might ask about upcoming event details. Another user might ask about purchasing tickets for a particular event.
What is an ideal workflow for such a chatbot?

A. The chatbot should only look at previous event information

B. There should be two different chatbots handling different types of user queries.

C. The chatbot should be implemented as a multi-step LLM workflow. First, identify the type of question asked, then route the question to the appropriate model. If it's an upcoming event question, send the query to a text-to-SQL model. If it's about ticket purchasing, the customer should be redirected to a payment platform.

D. The chatbot should only process payments

**Answer: C**

---

## Question: 55
A Generative AI Engineer at an automotive company would like to build a question-answering chatbot for customers to inquire about their vehicles. They have a database containing various documents of different vehicle makes, their hardware parts, and common maintenance information.

Which of the following components will NOT be useful in building such a chatbot?

A. Invite users to submit long, rather than concise, questions

B. Response-generating LLM

C. Embedding model

D. Vector database

**Answer: A**

---

## Question: 57
A Generative AI Engineer is creating a customer support bot that should respond differently to an end user based on the sentiment in their initial message. For example, if the end user's message was angry, the bot should try to de-escalate their negative sentiments as it solves the customer query. They want to make sure their approach follows best practices.

Which approach will do this?

A. Use an encoder-only LLM model to both detect sentiment and generate replies based upon the detected sentiment.

B. Implement a RAG architecture for how to respond to users depending on detected sentiment.

C. Use linear regression model to classify sentiment and feed the result to a system prompt for the LLM to respond.

D. Create a chain which first uses an LLM to classify sentiment, then changes system prompt for the customer interaction LLM based upon the initial customer query sentiment.

**Answer: D**

---

## Question: 64
A Generative AI Engineer is working with a retail company that wants to enhance its customer experience by automatically handling common customer inquiries. They are working on an LLM-powered AI solution that should improve response times while maintaining a personalized interaction. They want to define the appropriate input and LLM task to do this.

Which input/output pair will do this?

A. Input: Customer service chat logs; Output: Group the chat logs by users, followed by summarizing each user's interactions, then respond

B. Input: Customer service chat logs; Output: Find the answers to similar questions and respond with a summary

C. Input: Customer reviews; Output: Classify review sentiment

D. Input: Customer reviews; Output: Group the reviews by users and aggregate per-user average rating, then respond

**Answer: A**

---

## Question: 76
A Generative AI Engineer at a home appliance company has been asked to design an LLM based application that accomplishes the following business requirement: answer customer questions on home appliances using the associated instruction manuals.

Which set of high-level tasks should the Generative AI Engineer's system perform?

A. Split instruction manuals into chunks and embed into a vector store. Use the question to retrieve best matched chunks of manual, and use the LLM to generate a response to the user based upon the manual retrieved.

B. Create an interaction matrix of historical user questions and appliance instruction manuals. Use ALS to factorize the matrix and create embeddings. Calculate the embeddings of new queries and use them to find the best manual. Use an LLM to generate a response to the question based upon the manual retrieved.

C. Calculate averaged embeddings for each instruction manual, compare embeddings to user query to find the best manual. Pass the best manual with user query into an LLM with a large context window to generate a response to the employee.

D. Use an LLM to summarize all of the instruction manuals. Provide summaries of each manual and user query into an LLM with a large context window to generate a response to the user.

**Answer: A**

---

## Question: 78
A Generative AI Engineer received the following business requirements for an internal chatbot. The internal chatbot needs to know what types of questions the user asks and route them to appropriate models to answer the questions. For example, the user might ask about historical failure rates of a specific electrical part. Another user might ask about how to troubleshoot a piece of electrical equipment.

Available data sources include a database of electrical equipment PDF manuals and also a table with information on when an electrical part experiences failure.

Which workflow supports such a chatbot?

A. Parse the electrical equipment PDF manuals into a table of question and response pairs. That way, the same chatbot can query tables easily to answer questions about both historical failure rates and equipment troubleshooting.

B. The chatbot should be implemented as a multi-step LLM workflow. First, identify the type of question asked, then route the question to the appropriate model. If it's a historical failure rate question, send the query to a text-to-SQL model. If it's a troubleshooting question, then send the query to another model that summarizes the equipment-specific document and generates the response.

C. There should be two different chatbots handling different types of user queries.

D. The table with electrical part failures should be converted to a text document first. That way, the same chatbot can use the same document retrieval process to generate answers regardless of question types.

**Answer: B**
