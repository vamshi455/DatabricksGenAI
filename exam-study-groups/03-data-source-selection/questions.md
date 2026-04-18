# Group 03 — Picking Data Sources That Actually Help

**Paradigm:** A good data source must *contain information about the thing you are being asked*, not just be *correlated* with it. Eliminate sources whose fields only tell you *when* or *how much* — they don't explain *why*.

```mermaid
flowchart TD
    Q[User's question:<br/>'identify ticket root cause & resolution']
    Q --> CHECK{Does source contain<br/>root-cause / resolution content?}
    CHECK -->|Yes — fields exist or conversation content| KEEP[KEEP as context]
    CHECK -->|Only resolution TIME| DROP1[DROP — correlated, not causal]
    CHECK -->|Only usage frequency| DROP2[DROP — tells 'how much', not 'why']
    CHECK -->|Predicts future outages| DROP3[DROP — about future, not past tickets]
    KEEP --> A1[call_detail<br/>root_cause + resolution fields]
    KEEP --> A2[transcript Volume<br/>.txt conversation content]
```

---

## Question: 10
A Generative AI Engineer is responsible for developing a chatbot to enable their company's internal HelpDesk Call Center team to more quickly find related tickets and provide resolution. While creating the GenAI application work breakdown tasks for this project, they realize they need to start planning which data sources (either Unity Catalog volume or Delta table) they could choose for this application. They have collected several candidate data sources for consideration: call_rep_history: a Delta table with primary keys representative_id, call_id. This table is maintained to calculate representatives' call resolution from fields call_duration and call_start_time. transcript Volume: a Unity Catalog Volume of all recordings as a *.wav files, but also a text transcript as *.txt files. call_cust_history: a Delta table with primary keys customer_id, call_id. This table is maintained to calculate how much internal customers use the HelpDesk to make sure that the charge back model is consistent with actual service use. call_detail: a Delta table that includes a snapshot of all call details updated hourly. It includes root_cause and resolution fields, but those fields may be empty for calls that are still active. maintenance_schedule – a Delta table that includes a listing of both HelpDesk application outages as well as planned upcoming maintenance downtimes.
They need sources that could add context to best identify ticket root cause and resolution.
Which TWO sources do that? (Choose two.)

A. call_cust_history

B. maintenance_schedule

C. call_rep_history

D. call_detail

E. transcript Volume

**Answer: DE**
