# Module 01 — Foundations & Solution Design

## Why this module exists
The exam constantly tests **whether you can pick the right architecture for a business problem** before writing any code. Most wrong answers in Q4, Q19, Q20, Q21, Q44, Q76, Q78, Q94 are "technically works, but wrong shape for the requirement." This module is the mental checklist you run before modules 02–10.

---

## The 4-step decomposition (memorize this)

For any GenAI business requirement, answer in order:

1. **Input**: what data does the user give? (chat log, review text, email, image…)
2. **Output**: what shape must the system return? (JSON, a label, a long answer, a button, an SQL result…)
3. **Task**: what's the LLM *actually doing*? (summarize, classify, extract, retrieve+answer, route, reason+act)
4. **Data sources**: what does the system need access to for that task to succeed? Only pick sources that **change the answer**.

**Drill**:
- Q26 restaurant bookings → output is *buttons for booking details*, so task is structured extraction, not summarization.
- Q64 retail support bot → task is "answer similar questions with a summary," input is chat logs, output is the summary.
- Q10 helpdesk root-cause → the only sources that help identify *why* a ticket happened are the ones with resolution/root-cause content (`call_detail`, `transcript` Volume). Rep call history (resolution time) and maintenance schedule don't explain individual tickets.

---

## The architecture decision tree

```
Does the task need company-specific knowledge?
├── NO  → Prompt engineering only (Q9, Q63) or fine-tune for tone (Q38, Q56)
└── YES → Is the knowledge in structured tables?
         ├── NO  → RAG over a vector index (Q2, Q21, Q72, Q76)
         └── YES → Text-to-SQL agent (Q39, Q78, Q101)
                OR Feature Serving if latency-critical lookup (Q5, Q68)

Does the task need MULTIPLE capabilities or tools?
├── NO  → Single RAG chain
└── YES → Agent with tools (Q20, Q39, Q44, Q78, Q109)

Does the model need to GENERATE code, speech, or images?
└── Pick a task-specific model (Q42 CodeLlama, Q46 Whisper, Q98 CLIP)

Is the data confidential / regulated?
└── Use open-weight, self-hosted model (Q17 Llama2-70B), never a 3rd-party API
```

---

## When NOT to use RAG

Common exam trap: "add RAG" is the wrong answer when —

- The data is already **structured and queryable** — use SQL/Text-to-SQL (Q39).
- The data is **real-time** (scores, prices, inventory) — use Feature Serving / tool call (Q5, Q68, Q109).
- The issue is **tone/style**, not knowledge — use few-shot or fine-tune (Q38, Q56).
- The issue is **output format** — fix the prompt (Q14, Q16, Q63).
- The issue is **toxicity/safety** — use guardrails + upstream curation (Q7, Q60, Q79).

---

## When NOT to fine-tune

Another common trap (Q15, Q19, Q94):

- Fine-tuning **does not prevent hallucinations** about facts the base model doesn't know — use RAG.
- Fine-tuning **does not enforce confidentiality** — data access controls do.
- Fine-tuning is **not the cheapest fix for wrong retrieval** — fix chunking, embeddings, or reranking first.

Fine-tune when: you need consistent **tone/style/format** the prompt can't enforce, or a specialized domain task (code, medical).

---

## Picking data sources that actually help (Q10 drill)

For "identify ticket root cause and resolution":
- ✅ `call_detail` — has `root_cause` and `resolution` fields directly.
- ✅ `transcript` Volume — `.txt` transcripts contain the actual conversation where root cause is discussed.
- ❌ `call_rep_history` — only has resolution *time*, not *content*.
- ❌ `call_cust_history` — only has frequency of customer usage.
- ❌ `maintenance_schedule` — predicts outages, not explains past tickets.

**Rule**: a good data source must *contain information about the thing you are being asked*, not just be *correlated* with it.

---

## Exit exercise
Fill out `design-template.md` for the SnoPen AI capstone scenario. You'll reuse that filled-in design in every later module.
