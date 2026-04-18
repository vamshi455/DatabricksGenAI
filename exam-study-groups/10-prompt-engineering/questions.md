# Group 10 — Prompt Engineering: Format, JSON, Few-shot, Classification

**Paradigm:** A good prompt **(1)** describes the input, **(2)** describes the allowed outputs exactly, and **(3)** — if output format is strict — includes a **concrete example** (few-shot). For classification where the model "thinks too much," few-shot examples beat chain-of-thought.

```mermaid
flowchart TD
    GOAL[Goal: force specific<br/>output shape]
    GOAL --> SHAPE{Output shape?}
    SHAPE -->|Strict JSON| JSON[Prompt must include:<br/>1 Input description<br/>2 Output field names<br/>3 Concrete JSON example]
    SHAPE -->|One of N labels| LABEL[Describe inputs<br/>+ enumerate exact labels<br/>+ optional JSON wrap]
    SHAPE -->|Too chatty / extra reasoning| FEW[Few-shot prompting<br/>show label-only examples]
    SHAPE -->|Wrong format / explanation| FEW2[Few-shot of desired<br/>output format]

    OFFLINE[Offline batch extraction<br/>of product refs from reviews]
    OFFLINE --> NEEDED[Needed: prompt template,<br/>few-shot examples, return schema]
    OFFLINE -.not needed.-> VS[X vector search]
```

---

## Question: 14
A Generative AI Engineer is creating an LLM system that will retrieve news articles from the year 1918 and related to a user's query and summarize them. The engineer has noticed that the summaries are generated well but often also include an explanation of how the summary was generated, which is undesirable.
Which change could the Generative AI Engineer perform to mitigate this issue?

A. Split the LLM output by newline characters to truncate away the summarization explanation.

B. Tune the chunk size of news articles or experiment with different embedding models.

C. Revisit their document ingestion logic, ensuring that the news articles are being ingested properly.

D. Provide few shot examples of desired output format to the system and/or user prompt.

**Answer: D**

---

## Question: 16
A Generative AI Engineer interfaces with an LLM with prompt/response behavior that has been trained on customer calls inquiring about product availability. The LLM is designed to output "In Stock" if the product is available or only the term "Out of Stock" if not.
Which prompt will work to allow the engineer to respond to call classification labels correctly?

A. Respond with "In Stock" if the customer asks for a product.

B. You will be given a customer call transcript where the customer asks about product availability. The outputs are either "In Stock" or "Out of Stock". Format the output in JSON, for example: "call_id": "123", "label": "In Stock" .

C. Respond with "Out of Stock" if the customer asks for a product.

D. You will be given a customer call transcript where the customer inquires about product availability. Respond with "In Stock" if the product is available or "Out of Stock" if not.

**Answer: D**

---

## Question: 18
A Generative AI Engineer would like an LLM to generate formatted JSON from emails. This will require parsing and extracting the following information: order ID, date, and sender email. Here's a sample email:

```
Date: April 23, 2024
Time: 4:22 PM
From: anjali.thayer@computex.org
To: cust_service@realtek.com
Subject: Shipment details

Hey there,

I have a shipment (order ID is CD34RFT) can you please send me an update?

Thank you,
Anjali
```

They will need to write a prompt that will extract the relevant information in JSON format with the highest level of output accuracy.
Which prompt will do that?

A. You will receive customer emails and need to extract date, sender email, and order ID. You should return the date, sender email, and order ID information in JSON format.

B. You will receive customer emails and need to extract date, sender email, and order ID. Return the extracted information in JSON format.
Here's an example: "date": "April 16, 2024", "sender_email": "[email protected]", "order_id": "RE987D"

C. You will receive customer emails and need to extract date, sender email, and order ID. Return the extracted information in a human-readable format.

D. You will receive customer emails and need to extract date, sender email, and order ID. Return the extracted information in JSON format.

**Answer: B**

---

## Question: 50
A Generative AI Engineer interfaces with an LLM with instruction-following capabilities trained on customer calls inquiring about product availability. The LLM should output "Success" if the product is available or "Fail" if not.

Which prompt allows the engineer to receive call classification labels correctly?

A. You are a helpful assistant that reads customer call transcripts. Walk through the transcript and think step-by-step if the customer's inquiries are addressed successfully. Answer "Success" if yes; otherwise, answer "Fail".

B. You will be given a customer call transcript where the customer asks about product availability. Classify the call as "Success" if the product is available and "Fail" if the product is unavailable.

C. You will be given a customer call transcript where the customer asks about product availability. The outputs are either "Success" or "Fail". Format the output in JSON, for example: "call_id": "123", "label": "Succes" .

D. You will be given a customer call transcript. Answer "Success" if the customer call has been resolved successfully. Answer "Fail" if the call is redirected or if the question is not resolved.

**Answer: B**

---

## Question: 61
A Generative AI Engineer would like an LLM to parse and extract the following information: date, sender email, and order ID. The output should be formatted into JSON. Here's an email sample:

```
Date: April 16, 2024
Time: 3:45 PM
From: sarah.lee925@gmail.com
To: customer_service@smart_thermostat.com
Subject: Order update

Hi,

Can I get a status update on my order? The order ID is RE987D.

Thank you,
Sarah
```

They need a prompt that will extract and output the required information in JSON with the highest level of output accuracy.

Which prompt will do that?

A. You will receive customer emails and need to extract date, sender email, and order ID. Return the extracted information in a human-readable format.

B. You will receive customer emails and need to extract date, sender email, and order ID. Return the extracted information in JSON format.

C. You will receive customer emails and need to extract date, sender email, and order ID. Return the extracted information in JSON format.
Here's an example: "date":"April 16, 2024", "sender_email":"[email protected]", "order_id":"RE987D"

D. You will receive customer emails and need to extract date, sender email, and order IYou should return the date, sender email, and order ID information in JSON format.

**Answer: C**

---

## Question: 63
A Generative AI Engineer is using an LLM to classify species of edible mushrooms based on text descriptions of certain features. The model is returning accurate responses in testing and the Generative AI Engineer is confident they have the correct list of possible labels, but the output frequently contains additional reasoning in the answer when the Generative AI Engineer only wants to return the label with no additional text.

Which action should they take to elicit the desired behavior from this LLM?

A. Use few shot prompting to instruct the model on expected output format

B. Use zero shot prompting to instruct the model on expected output format

C. Use zero shot chain-of-thought prompting to prevent a verbose output format

D. Use a system prompt to instruct the model to be succinct in its answer

**Answer: A**

---

## Question: 100
A company receives product reviews from their online store and from social media. The reviews come in many formats. The company needs to understand which product is being referenced in each review to improve their customer service. One of their data scientists designs an offline batch application using GenAI that will extract all product references from each review.
Which component is least useful for the application?

A. Vector search

B. Few-shot examples

C. Return schema

D. Prompt template

**Answer: A**
