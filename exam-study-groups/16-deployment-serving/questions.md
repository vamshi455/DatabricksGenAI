# Group 16 — Deployment & Model Serving

**Paradigm:** Standard Databricks deploy path = **MLflow log → UC register → Serving endpoint**. Pick the **throughput mode** based on load + cost: PPT for low volume, PT for guaranteed high volume. For secrets use **environment variables**. For multi-workspace sharing use **UC + READ grants**, not exports.

```mermaid
flowchart LR
    TRAIN[Train model] --> LOG[mlflow.log_model<br/>during training]
    LOG --> REG[Register directly<br/>to Unity Catalog via MLflow API]
    REG --> EP[Start a Serving Endpoint]
    EP --> VOL{Request volume?}
    VOL -->|Low — uncertain| PPT[Pay-Per-Token PPT<br/>cost guarantees]
    VOL -->|High, predictable| PT[Provisioned Throughput PT<br/>performance guarantees]

    SEC[Pass secrets?] --> ENV[Environment variables]
    AUTH[Prod auth?] --> SP[Access token on a Service Principal]
    SHARE[Dev + Prod workspaces] --> UC[Log directly to UC, enable READ in dev]

    BATCH[Batch scoring large SQL table] --> AIQ[ai_query on PT endpoint<br/>cost + time efficient for ~1M rows]
    BATCH_SMALL[Nightly 100s of rows] --> AIQ_PPT[ai_query on Pay-Per-Token]
```

---

## Question: 25
A Generative AI Engineer is tasked with deploying an application that takes advantage of a custom MLflow Pyfunc model to return some interim results.
How should they configure the endpoint to pass the secrets and credentials?

A. Use spark.conf.set ()

B. Pass variables using the Databricks Feature Store API

C. Add credentials using environment variables

D. Pass the secrets in plain text

**Answer: C**

---

## Question: 27
What is an effective method to preprocess prompts using custom code before sending them to an LLM?

A. Directly modify the LLM's internal architecture to include preprocessing steps

B. It is better not to introduce custom code to preprocess prompts as the LLM has not been trained with examples of the preprocessed prompts

C. Rather than preprocessing prompts, it's more effective to postprocess the LLM outputs to align the outputs to desired outcomes

D. Write a MLflow PyFunc model that has a separate function to process the prompts

**Answer: D**

---

## Question: 36
A Generative AI Engineer has already trained an LLM on Databricks and it is now ready to be deployed.
Which of the following steps correctly outlines the easiest process for deploying a model on Databricks?

A. Log the model as a pickle object, upload the object to Unity Catalog Volume, register it to Unity Catalog using MLflow, and start a serving endpoint

B. Log the model using MLflow during training, directly register the model to Unity Catalog using the MLflow API, and start a serving endpoint

C. Save the model along with its dependencies in a local directory, build the Docker image, and run the Docker container

D. Wrap the LLM's prediction function into a Flask application and serve using Gunicorn

**Answer: B**

---

## Question: 37
A Generative AI Engineer developed an LLM application using the provisioned throughput Foundation Model API. Now that the application is ready to be deployed, they realize their volume of requests are not sufficiently high enough to create their own provisioned throughput endpoint. They want to choose a strategy that ensures the best cost-effectiveness for their application.
What strategy should the Generative AI Engineer use?

A. Switch to using External Models instead

B. Deploy the model using pay-per-token throughput as it comes with cost guarantees

C. Change to a model with a fewer number of parameters in order to reduce hardware constraint issues

D. Throttle the incoming batch of requests manually to avoid rate limiting issues

**Answer: B**

---

## Question: 58
A Generative AI Engineer is ready to deploy an LLM application written using Foundation Model APIs. They want to follow security best practices for production scenarios.

Which authentication method should they choose?

A. Use OAuth machine-to-machine authentication

B. Use an access token belonging to service principals

C. Use an access token belonging to any workspace user

D. Use a frequently rotated access token belonging to either a workspace user or a service principal

**Answer: B**

---

## Question: 66
A Generative AI Engineer wants their finetuned LLMs in their prod Databricks workspace available for testing in their dev workspace as well. All of their workspaces are Unity Catalog enabled and they are currently logging their models into the Model Registry in MLflow.
What is the most cost-effective and secure option for the Generative AI Engineer to accomplish their goal?

A. Use an external model registry which can be accessed from all workspaces.

B. Use MLflow to log the model directly into Unity Catalog, and enable READ access in the dev workspace to the model.

C. Setup a duplicate training pipeline in dev, so that an identical model is available in dev.

D. Setup a script to export the model from prod and import it to dev.

**Answer: B**

---

## Question: 75
A Generative AI Engineer developed an LLM application using the pay-per-token Foundation Model API. Now that the application is ready to be deployed, they would like to ensure the model endpoint can serve high incoming volumes of requests in production.

What should the Generative AI Engineer consider?

A. Switch to using External Models instead

B. Throttle the incoming batch of requests manually to avoid rate limiting issues

C. Change to a model with a fewer number of parameters in order to reduce hardware constraint issues

D. Deploy the model using provisioned throughput as it comes with performance guarantees

**Answer: D**

---

## Question: 89
All of the following are python APIs used to query Databricks foundation models. When running in an interactive notebook, which of the following libraries does not automatically use the current session credentials?

A. OpenAI client

B. REST API via requests library

C. MLflow Deployments SDK

D. Databricks Python SDK

**Answer: B**

---

## Question: 101
A company has about one million IT tickets in plain-text saved to a table in Unity Catalog. They want to both analyze the resolution and root cause analysis of the issue as well as extract various components from the text such as the ticket subject, time to resolution, and assigned engineer, using Llama 3.370 B or a similar sized model, and then they want to save those extracted fields to their own columns in the same SQL table for further downstream analytics.
Which of the following strategies will be the most cost and time effective assuming about 250 tokens per ticket?

A. ai_query () calling a Provisioned Throughput endpoint

B. ai_query() calling a Pay-Per-Token endpoint

C. ai_query() calling a custom GPU model serving endpoint

D. Databricks notebook with the model loaded directly on a 8xA10 cluster

**Answer: B**

> Note: The PDF marks **B** as the answer. For 1M rows × 250 tokens each = ~250M tokens; in practice Provisioned Throughput (A) is often the community-recommended answer for high-volume batch. Memorize the PDF answer for the exam.

---

## Question: 103
A Generative AI Engineer has written the following code snippet in the driver notebook using the Mosaic AI Agent Framework:

```python
with mlflow.start_run():
    logged_chain_info = mlflow.pyfunc.log_model(
        python_model=chain_notebook_path,
        artifact_path="chain",
        input_example=input_example,
        example_no_conversions=True
    )
```

However, the resources are not being logged. Which aspect of their code is causing this?

A. The code is missing the required resources parameter to specify dependencies like vector search index and serving endpoints

B. There is no issue with their code; PyFunc automatically detects resources like LangChain

C. Resources cannot be logged with PyFunc models

D. The issue is in the artifact_path parameter which should contain resource information

**Answer: A**

---

## Question: 110
A company selling gourmet mushroom growing supplies has a script that runs once per day to scrape various social media platforms for posts that mention its name. The scraped text data is loaded into a Delta table each night for a downstream processing task that summarizes each post and its sentiment for internal use. Given the small size of the company, they only get a couple hundred posts per day.
Which solution best optimizes for cost and ease of implementation?

A. Schedule a nightly SQL query with ai_query() calling a Pay-Per-Token endpoint

B. Schedule a nightly SQL query with ai_query() calling a Provisioned Throughput endpoint

C. Schedule a nightly job that runs a notebook to download the model locally, process the records, and terminate the cluster

D. Schedule a nightly job to call OpenAI's batch inference API, save the results, and terminate the cluster

**Answer: A**
