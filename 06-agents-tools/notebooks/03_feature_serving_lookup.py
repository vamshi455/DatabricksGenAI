# Databricks notebook source
# MAGIC %md
# MAGIC # 06.03 — Feature Serving as an agent tool (Q5, Q68)
# MAGIC
# MAGIC When the answer depends on **live Delta data**, the right shape is:
# MAGIC 1. Create an Online Table synced from the Delta source
# MAGIC 2. Create a FeatureSpec → Feature Serving endpoint
# MAGIC 3. Call the endpoint as a tool inside the agent
# MAGIC
# MAGIC Distractors (Q68): write to an external MySQL, embed each row, text-to-SQL direct. All add complexity and staleness.

# COMMAND ----------

# MAGIC %pip install -q databricks-feature-engineering>=0.6 databricks-sdk>=0.30 langchain-databricks>=0.1.0
# MAGIC dbutils.library.restartPython()

# COMMAND ----------

from databricks.sdk import WorkspaceClient
from databricks.feature_engineering import FeatureEngineeringClient, FeatureLookup
from databricks.feature_engineering.entities.feature_serving_endpoint import ServedEntity, EndpointCoreConfig
import pandas as pd, time

w = WorkspaceClient()
fe = FeatureEngineeringClient()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1 — source Delta table: live showtimes by location

# COMMAND ----------

spark.sql("CREATE SCHEMA IF NOT EXISTS genai.feat")
spark.sql("""
CREATE OR REPLACE TABLE genai.feat.showtimes
(location_id STRING NOT NULL, movie STRING, showtime_iso STRING,
  CONSTRAINT pk_showtimes PRIMARY KEY (location_id))
""")
spark.sql("""INSERT INTO genai.feat.showtimes VALUES
  ('BOS-01','Dune: Part Three','2026-04-16T19:30'),
  ('SEA-11','Oppenheimer 2','2026-04-16T20:15'),
  ('AUS-07','Paddington 4','2026-04-16T18:00')""")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2 — create an Online Table mirror
# MAGIC (skip if already created in your workspace)

# COMMAND ----------

from databricks.sdk.service.catalog import OnlineTableSpec, OnlineTableSpecTriggeredSchedulingPolicy
try:
    w.online_tables.create(
        name="genai.feat.showtimes_online",
        spec=OnlineTableSpec(
            source_table_full_name="genai.feat.showtimes",
            primary_key_columns=["location_id"],
            run_triggered=OnlineTableSpecTriggeredSchedulingPolicy(),
        ),
    )
except Exception as e:
    print("Online table may already exist:", e)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3 — FeatureSpec + Feature Serving endpoint

# COMMAND ----------

SPEC = "genai.feat.showtimes_spec"
try:
    fe.create_feature_spec(
        name=SPEC,
        features=[FeatureLookup(
            table_name="genai.feat.showtimes",
            lookup_key="location_id",
            feature_names=["movie","showtime_iso"],
        )],
    )
except Exception as e:
    print(e)

ENDPOINT = "showtimes-feature-endpoint"
try:
    w.serving_endpoints.create(
        name=ENDPOINT,
        config=EndpointCoreConfig(
            served_entities=[ServedEntity(
                entity_name=SPEC,
                workload_size="Small",
                scale_to_zero_enabled=True,
            )],
        ).as_dict(),
    )
except Exception as e:
    print(e)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4 — wrap the endpoint as a LangChain tool

# COMMAND ----------

from langchain_core.tools import tool

@tool
def lookup_showtime(location_id: str) -> str:
    """Get the next scheduled movie and showtime for a cinema location_id."""
    r = w.serving_endpoints.query(
        name=ENDPOINT,
        dataframe_records=[{"location_id": location_id}],
    )
    out = r.outputs
    return f"Location {location_id}: {out[0]['movie']} at {out[0]['showtime_iso']}"

print(lookup_showtime.invoke({"location_id":"BOS-01"}))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Why this wins (Q68 A ✅)
# MAGIC
# MAGIC | Distractor | Why it loses |
# MAGIC |---|---|
# MAGIC | Write Delta contents to an embedding/vector index periodically | Staleness + cost of re-embedding + no real key lookup semantic |
# MAGIC | Text-to-SQL on user input directly | Latency + injection risk, no guarantee of correct location_id |
# MAGIC | Push to MySQL periodically | Extra infra; breaks governance |
# MAGIC | **FeatureSpec + Online Table + Feature Serving** | **Sub-100 ms, fresh, governed by UC** |
