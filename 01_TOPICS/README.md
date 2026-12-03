# Topics Index

**19 active topics, in learning order (+ 13 deferred to `_later/`). Every topic is learned twice — Level 1 (basics), then Level 2 (intermediate).**

Every folder has the same 8 files — learn the pattern once, never hunt for anything again.

```
README.md  ·  1_theory.md  ·  2_summary.md  ·  3_examples.md
4_drills.md  ·  5_interview_qa.md  ·  6_flashcards.md  ·  7_resources.md
```

---

## ⭐ The Core Seven — the destination

| Topic | Days | Why |
|---|---|---|
| **09 · RAG** | **8** | 89% of JDs. The #1 skill. |
| **11 · Agents + 13 · LangGraph** | **10** | Agentic jobs grew 280%; demand:supply 3.2:1. Includes subagents, hand-built AND framework |
| **03 · LLM Fundamentals** | **2** | Everything sits on this |
| **02 · Transformers** | **2** | The "why" under LLMs |
| **08 · Embeddings & Vector DBs** | **2** | 71% of JDs. RAG needs it. |
| **12 · LangChain** | **2** | 82% of JDs |

**These stayed exactly as deep as before this restructuring — only the surrounding, less-asked topics were removed to protect this depth.**

---

## The learning order

```
FOUNDATION      Git → Python
     ↓
HOW LLMs WORK   ⭐ TRANSFORMERS
     ↓
LLM CORE        ⭐ LLM Fundamentals → APIs → Prompting → Structured Output
     ↓
DATA LAYER      Doc Ingestion → ⭐ EMBEDDINGS
     ↓
⭐⭐⭐ RAG       8 days — the #1 skill
     ↓
⭐⭐⭐ AGENTS    5 days — incl. a hand-built subagent/supervisor pattern
     ↓
FRAMEWORKS      LangChain → ⭐ LangGraph (incl. subagents, the framework version) → MCP
     ↓
MEASURE & SHIP  Evals → FastAPI → Testing → Docker → Git for Teams
```

**Why this order:**
1. **Transformers before LLM Fundamentals** — can't understand context windows or temperature without knowing what's underneath
2. **Embeddings before RAG** — RAG is "embed, retrieve, stuff into a prompt." Learning it without embeddings is memorising
3. **Subagents by hand before subagents in LangGraph** — Agents Day 27 builds a supervisor + subagent pattern with no framework at all, so LangGraph Day 32's version is recognized as a convenience, not new magic
4. **Frameworks last** — build RAG and the agent loop by hand first, so LangChain is a convenience, not magic

---

## All 19 active topics — both levels, every one

| # | Topic | **L1 (basics)** | **L2 (intermediate)** | Days |
|---|---|---|---|---|
| | **PHASE 1 — FOUNDATION** | | | |
| 00 | Environment, Git & GitHub | Day 1 — solo Git | Day 37 — teams, PRs, rebase | 1 + partial |
| 01 | Python for AI | Day 2 | Day 36 — async, DI, testability | 1 + partial |
| | **PHASE 2 — HOW LLMs WORK** | | | |
| 02 | ⭐ **Transformers** | Day 4 — architecture | Day 5 — attention & internals | **2** |
| | **PHASE 3 — LLM CORE** | | | |
| 03 | ⭐ **LLM Fundamentals** | Day 7 | Day 14 — routing, caching, budgets | **2 (incl. shared)** |
| 04 | APIs, HTTP & Postman | Day 8 | Day 36 | 1 + partial |
| 05 | Prompt Engineering | Day 9 | Day 14 — prompt modules, A/B | 2 (incl. shared) |
| 06 | Structured Output | Day 10 | Day 14 | 1 + partial |
| | **PHASE 4 — DATA LAYER** | | | |
| 07 | Document Ingestion | Day 12 | Day 20 — incremental re-indexing | 1 + partial |
| 08 | ⭐ **Embeddings & Vector DBs** | Day 13 | Day 14 — HNSW, ANN tuning | **2 (incl. shared)** |
| | **PHASE 5 — RAG** | | | |
| 09 | ⭐⭐⭐ **RAG** | Days 15–17 | Days 19–21 — hybrid, rerank, agentic | **8** |
| | **PHASE 6 — AGENTS** | | | |
| 10 | Tools & Function Calling | Day 23 | Days 32 — tools inside agents | 1 + partial |
| 11 | ⭐⭐⭐ **Agents & Agentic AI** | Days 24–25 | Days 26–27 — planning, context, **hand-built subagents** | **5 (incl. Tools)** |
| | **PHASE 7 — FRAMEWORKS** | | | |
| 12 | **LangChain** | Day 28 — LCEL | Day 29 — retrievers, tools, callbacks | **2** |
| 13 | ⭐⭐ **LangGraph & Multi-Agent** | Day 30 — state, cycles | Days 31–32 — HITL, **subagents (framework)** | **3** |
| 14 | MCP | Day 33 — a simple server | Day 33 — resources, prompts, auth | 1 |
| | **PHASE 8 — MEASURE & SHIP** | | | |
| 15 | ⭐ **Evals** | Day 18 — golden dataset | Day 34 — RAGAS, LLM-judge, agent evals | 2 |
| 16 | FastAPI & Flask | Day 35 — routes, Pydantic | Day 36 — async, DI, SSE, Flask | 2 |
| 17 | Testing | Day 10 | Day 36 — mocking the LLM | 1 + partial |
| 18 | Docker | Day 1 — concept | Day 37 — Dockerfile, compose | 1 + partial |

**~273 hours over 39 days.**

---

## 🚩 Deferred — `_later/` (13 topics, two rounds)

Not deleted — my second 6+ weeks.

### Round 1 — deployment-adjacent
| Topic | Hrs | Learn it |
|---|---|---|
| AWS · Deployment · CI/CD | 15 | Right after Day 39 — highest-value deferred item |
| System Design for AI | 11 | Week 7–8, before serious interviewing |
| Security & AI Security | 6 | Week 8 *(basics stay in Days 1, 9)* |
| Production AI Patterns | 4 | Week 8 |
| Observability (Langfuse) | 3 | Week 7 |
| Fine-tuning / LoRA hands-on | 1 | Week 9+ *(the "RAG vs fine-tuning" answer stays in Day 20)* |

### Round 2 — foundational ML/data topics, removed on senior's second review
| Topic | Hrs | Learn it |
|---|---|---|
| Jupyter, Pandas & NumPy | 7 | Whenever a future topic needs it |
| Machine Learning Foundations | 14 | Week 7+, if targeting ML-generalist roles too |
| Deep Learning & PyTorch | 14 | Week 7+ |
| NLP & HuggingFace | 7 | Week 7+ |
| Databases: SQL & MongoDB | 7 | Week 7+ *(minimal SQL for pgvector already taught inside RAG Day 20)* |
| Streamlit | 3 | Week 7+ *(capstones use FastAPI/CLI instead for now)* |
| Speech AI | 7 | Week 7+ *(ScreenerAI's real use case — picked up as soon as capacity allows)* |
