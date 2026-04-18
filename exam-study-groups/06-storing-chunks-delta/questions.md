# Group 06 — Storing Chunks in Delta for Vector Search Ingestion

**Paradigm:** Vector Search ingests a Delta table where **one chunk = one row**, each row has a **unique id**, and the table has **Change Data Feed (CDF) enabled**. Anything else (arrays of chunks, JSON files in Volume, pickles) fails ingestion or is slow.

```mermaid
flowchart LR
    INPUT[Parsed doc dataframe<br/>col: filename<br/>col: array of chunks]
    INPUT --> FLATTEN[Flatten — explode array<br/>→ one row per chunk]
    FLATTEN --> UID[Add unique id per row]
    UID --> CDF[Enable Change Data Feed<br/>on output Delta table]
    CDF --> READY[Ready for<br/>create_delta_sync_index]
    style CDF fill:#fff3cd
    style READY fill:#d4edda

    B1[Split into train/test] -.wrong.-> X1[X]
    B2[JSON per section in UC Volume] -.wrong.-> X2[X]
    B3[Keep array-column as-is] -.wrong.-> X3[X]
```

**Why CDF?** `create_delta_sync_index` uses CDF to know what changed — without it, index creation fails.

---

## Question: 34
A Generative AI Engineer has successfully ingested unstructured documents and chunked them by document sections. They would like to store the chunks in a Vector Search index. The current format of the dataframe has two columns: (i) original document file name (ii) an array of text chunks for each document.
What is the most performant way to store this dataframe?

A. Split the data into train and test set, create a unique identifier for each document, then save to a Delta table

B. Flatten the dataframe to one chunk per row, create a unique identifier for each row, and save to a Delta table

C. First create a unique identifier for each document, then save to a Delta table

D. Store each chunk as an independent JSON file in Unity Catalog Volume. For each JSON file, the key is the document section name and the value is the array of text chunks for that section

**Answer: B**

---

## Question: 52
A Generative AI Engineer has written scalable PySpark code to ingest unstructured PDF documents and chunk them in preparation for storing in a Databricks Vector Search index. Currently, the two columns of their dataframe include the original filename as a string and an array of text chunks from that document.

What set of steps should the Generative AI Engineer perform to store the chunks in a ready-to-ingest manner for Databricks Vector Search?

A. Use PySpark's autoloader to apply a UDF across all chunks, formatting them in a JSON structure for Vector Search ingestion.

B. Flatten the dataframe to one chunk per row, create a unique identifier for each row, and enable change feed on the output Delta table.

C. Utilize the original filename as the unique identifier and save the dataframe as is.

D. Create a unique identifier for each document, flatten the dataframe to one chunk per row and save to an output Delta table.

**Answer: B**

---

## Question: 104
A Generative AI Engineer processes PDF files by parsing the text, dividing it into chunks, and storing the computed embeddings in a Delta table designated as the source table. However, when attempting to create a Mosaic AI Vector Index based on this source table, the index creation fails. They need to consider the most likely cause for the failure.

Which is the most likely cause?

A. Change Data Feed (CDF) is not enabled for the source table.

B. The sync mode is set to "Triggered."

C. The embedding column to be synced must be a string instead of precomputed embeddings.

D. The embedding model to be used is not defined.

**Answer: A**
