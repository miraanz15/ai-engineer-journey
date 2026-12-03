# Master Plan — 39 Days to Interview-Ready AI Engineer

**7 hrs/day ≈ 273 hours · 19 active topics (+ 13 deferred to `_later/`) · 8 phases**

**Every topic is learned twice — Level 1 (basics) then Level 2 (intermediate).**

---

## What this plan is built around

My senior reviewed the plan a second time and said: **remove Jupyter/Pandas/NumPy, ML Foundations, Deep Learning & PyTorch, NLP & HuggingFace, Databases (SQL & MongoDB), Streamlit, and Speech AI** — keep the main focus on **LLM · RAG · Agents & Agentic AI (including subagents) · LangChain · LangGraph**, with Transformers and Embeddings & Vector DBs staying too (RAG needs Embeddings; Transformers explains how LLMs actually work underneath).

So 7 more topics moved to `_later/`, on top of the 6 already deferred from the first restructuring. **Every freed hour went into RAG and Agents** — the two deepest, most-asked topics.

| | v2 (previous) | v3 (this plan) |
|---|---|---|
| Active topics | 26 | **19** |
| Days | 45 | **39** |
| RAG | 7 days (38 hrs) | **8 days (45 hrs)** |
| Agents | 4 days (incl. Tools) | **5 days (incl. Tools)** |
| Core topics kept | RAG, Agents, LangGraph, LangChain, Transformers, LLM, Embeddings | **unchanged — same seven** |

**Why 39 and not 45:**
- Removing 7 topics freed **8 full teaching days** (Pandas/Jupyter, ML L1+L2, DL L1+L2, NLP L1, Databases, Speech AI) plus lighter load on 4 more days that kept a neighboring topic but dropped a sub-part (Transformers/NLP-L2 day, Doc Ingestion/Streamlit day, RAG-citations/Streamlit-L2 day, Evals-L2/Pandas-L2 day)
- **+2 days went straight back into the core:** RAG gets a new Day — agentic RAG, multi-hop, production hardening — and Agents gets a new Day — the hand-built supervisor + subagent pattern, practiced by hand *before* LangGraph teaches the framework version of the same idea
- **Net: −8 +2 = −6 days** applied to 45 → confirmed at **39 days**

---

## The learning order (unchanged in spirit — just shorter)

```
FOUNDATION      Git → Python
     ↓
HOW LLMs WORK   ⭐ TRANSFORMERS
     ↓
LLM CORE        ⭐ LLM Fundamentals → APIs → Prompting → Structured Output
     ↓
DATA LAYER      Doc Ingestion → ⭐ EMBEDDINGS
     ↓
⭐⭐⭐ RAG       the #1 skill — 8 days
     ↓
⭐⭐⭐ AGENTS    5 days, incl. a hand-built subagent pattern
     ↓
FRAMEWORKS      LangChain → ⭐ LangGraph (incl. subagents, framework version) → MCP
     ↓
MEASURE & SHIP  Evals → FastAPI → Testing → Docker → Git for Teams
```

1. **Transformers before LLM Fundamentals** — can't understand context windows or temperature without knowing what's underneath
2. **Embeddings before RAG** — RAG is "embed, retrieve, stuff into a prompt"
3. **Subagents by hand before subagents in LangGraph** — the hand-built agent loop (Day 27) now explicitly includes a supervisor-delegates-to-subagents exercise, so LangGraph's version (Day 32) is a convenience on something already understood, not new magic
4. **Frameworks last** — build RAG and the agent loop by hand first

---

# PHASE 1 — FOUNDATION (Days 1–3)

| Day | Topic | Build | Done |
|---|---|---|---|
| 1 | Environment · **Git L1** · Docker concept | My Learning Repo (on GitHub) | - [x] |
| 2 | **Python L1** | Contact Book CLI | - [ ] |
| 3 | 🔁 Review + 🧩 **Integration 1** + **Mock #1** | Data Cleaning Tool | - [ ] |

# PHASE 2 — HOW LLMs WORK (Days 4–6)

| Day | Topic | Build | Done |
|---|---|---|---|
| 4 | ⭐ **Transformers L1** — architecture | Attention by hand: paper → NumPy | - [ ] |
| 5 | ⭐ **Transformers L2** — internals & the real thing | Inspect a real HF model's layers | - [ ] |
| 6 | 🔁 Review + **Mock #2** | Blank-page rebuild | - [ ] |

# PHASE 3 — LLM CORE (Days 7–11)

| Day | Topic | Build | Done |
|---|---|---|---|
| 7 | ⭐ **LLM Fundamentals L1** | LLM Parameter Explorer | - [ ] |
| 8 | **APIs · HTTP · Postman L1** · first Groq calls | Chatbot with memory | - [ ] |
| 9 | **Prompt Engineering L1** *(incl. prompt injection)* | Prompt lab — 5 styles, measured | - [ ] |
| 10 | **Structured Output L1** + **Testing L1** | Resume → JSON extractor + tests | - [ ] |
| 11 | 🔁 Review + 🧩 **Integration 2** + **Mock #3** | Smart CLI Assistant | - [ ] |

# PHASE 4 — DATA LAYER (Days 12–14)

| Day | Topic | Build | Done |
|---|---|---|---|
| 12 | **Doc Ingestion L1** *(CLI/API output — no Streamlit)* | Doc loader | - [ ] |
| 13 | ⭐ **Embeddings & Vector DBs L1** | Embedding playground | - [ ] |
| 14 | ⭐ **Embeddings L2** + **LLM L2** + **Prompting L2** + **Structured L2** | Vector search tuned & measured | - [ ] |

# PHASE 5 — ⭐⭐⭐ RAG (Days 15–22) — *8 days, the heart of the plan*

| Day | Topic | Build | Done |
|---|---|---|---|
| 15 | **RAG L1 Pt 1** — the full pipeline | First working RAG | - [ ] |
| 16 | **RAG L1 Pt 2** — chunking deep dive | Chunking lab: 4 strategies | - [ ] |
| 17 | **RAG L1 Pt 3** — citations · grounding guard *(API/CLI — no Streamlit)* | **AskMyDocs** | - [ ] |
| 18 | ⭐ **Evals L1** — how do you know it's good? | Golden dataset + eval harness | - [ ] |
| 19 | **RAG L2 Pt 1** — hybrid search + reranking | Measured vs Day-17 baseline | - [ ] |
| 20 | **RAG L2 Pt 2** — query transformation · pgvector · *RAG vs fine-tuning* | Production RAG | - [ ] |
| 21 | 🆕 **RAG L2 Pt 3** — agentic RAG · multi-hop · multi-tenant · cost/latency · eval-driven chunk tuning | Agentic RAG extension | - [ ] |
| 22 | 🔁 Review + 🏆 **CAPSTONE 1** + **Mock #4** | **DocBrain** | - [ ] |

# PHASE 6 — ⭐⭐⭐ AGENTS (Days 23–27)

| Day | Topic | Build | Done |
|---|---|---|---|
| 23 | **Tools & Function Calling L1** | Tool Box — 4 tools + dispatcher | - [ ] |
| 24 | **Agents L1 Pt 1** — ReAct loop, by hand | Hand-built agent | - [ ] |
| 25 | **Agents L1 Pt 2** — memory · stopping · cost | Agent with real memory | - [ ] |
| 26 | **Agents L2** — planning patterns · context engineering | Multi-step research agent | - [ ] |
| 27 | 🆕 **Agents L2 Pt 2** — hand-built **supervisor + subagent** pattern, before any framework | Hand-built supervisor + subagents | - [ ] |

# PHASE 7 — FRAMEWORKS (Days 28–33)

| Day | Topic | Build | Done |
|---|---|---|---|
| 28 | **LangChain L1** — LCEL · runnables · prompts · parsers | Chains, hands-on | - [ ] |
| 29 | **LangChain L2** — retrievers · chains · tools · callbacks | **RAG rebuilt in LangChain** | - [ ] |
| 30 | ⭐ **LangGraph L1** — state · nodes · edges · cycles | First graph with a loop | - [ ] |
| 31 | ⭐ **LangGraph L2 Pt 1** — checkpointing · HITL · self-correction | Self-correcting RAG graph | - [ ] |
| 32 | ⭐ **LangGraph L2 Pt 2** — multi-agent · **subagents (framework version)** · supervisor | Supervisor + subagents, in LangGraph | - [ ] |
| 33 | **MCP L1 + L2** + **Mock #5** | MCP server for my RAG | - [ ] |

# PHASE 8 — MEASURE & SHIP (Days 34–39)

| Day | Topic | Build | Done |
|---|---|---|---|
| 34 | ⭐ **Evals L2** — RAGAS · LLM-judge · **agent evals** | Full eval suite | - [ ] |
| 35 | **FastAPI L1** — routes · Pydantic models · `/docs` | RAG agent as an API | - [ ] |
| 36 | **FastAPI L2** — async · DI · SSE + **Flask** + **Testing L2** + **APIs L2** + **Python L2** | Tested, streaming API | - [ ] |
| 37 | **Docker L2** + **Git L2 (teams: branching, PRs, review, rebase)** | Containerised stack | - [ ] |
| 38 | 🏆 **CAPSTONE 2** | **ScreenerAI-Lite** | - [ ] |
| 39 | **Mock #6, #7, #8** + portfolio · resume · pitch | Job-ready | - [ ] |

---

## 🏆 The two capstones

**CAPSTONE 1 — "DocBrain" `Day 22`**
A RAG system built **entirely by hand — no frameworks.** FastAPI/CLI + Groq + ChromaDB + pgvector + hybrid search + reranking + citations + grounding guard + a real eval suite. *(No Streamlit UI or MongoDB — deferred topics.)*
> *"I built RAG from scratch — chunking, embeddings, retrieval, reranking, evals — before I ever touched LangChain."*

**CAPSTONE 2 — "ScreenerAI-Lite" `Day 38`**
My real work project, rebuilt. FastAPI + **LangGraph multi-agent with subagents** + hybrid RAG + pgvector + Docker + pytest + full eval suite. *(No Whisper/TTS or Streamlit — deferred topics; voice gets added back once Speech AI is taught in week 7+.)*
> *"I rebuilt my company's AI interview platform with a LangGraph agent system — here's the repo."*

---

## Weekly rhythm

| Day | Special |
|---|---|
| **3 · 6 · 11 · 22 · 33 · 39** | Review day + mock interview |
| Every 7th day | Sunday — 45-min **blank-page rebuild** from memory |
| **3 · 11 · 22 · 38** | Integration project or capstone |

**8 mock interviews total:** Days 3 · 6 · 11 · 22 · 33 · 39 (×3)

## Every day, 7 hours

```
0:00–0:30+ 🔁 Revision      full cumulative flashcard recall, Day 1 → yesterday
0:30–2:30  📘 Learn         analogy → diagram → demo (two-layer: simple, then technical)
2:30–3:30  🏋️ Drills        45 min today + 10 min throwback
3:30–5:30  🔨 Build         I write the code
5:30–6:30  ❓ Interview     questions answered out loud
6:30–7:00  ✍️ Write up      fill topic files (exhaustive, two-layer) + active read-through of today's own files, tick boxes, commit, push
```

---

## 🚩 Deferred — `01_TOPICS/_later/` (13 topics total, two rounds of deferral)

### Round 1 (deferred first — weeks 7–9, deployment-adjacent)
| Topic | Hrs | When |
|---|---|---|
| AWS · Deployment · CI/CD | 15 | Right after Day 39 |
| System Design for AI | 11 | Week 7–8, before serious interviewing |
| Observability (Langfuse) | 3 | Week 7 |
| Security & AI Security | 6 | Week 8 *(basics stay in Days 1, 9)* |
| Production AI Patterns | 4 | Week 8 |
| Fine-tuning / LoRA hands-on | 1 | Week 9+ *(the "RAG vs fine-tuning" answer stays in Day 20)* |

### Round 2 (deferred this restructuring — foundational ML/data topics, not needed for the LLM/RAG/Agents core)
| Topic | Hrs | When |
|---|---|---|
| Jupyter, Pandas & NumPy | 7 | Whenever a future topic genuinely needs it (can be picked up in under a day) |
| Machine Learning Foundations | 14 | Week 7+, if applying to ML-generalist (not just AI-engineer) roles |
| Deep Learning & PyTorch | 14 | Week 7+, same as above |
| NLP & HuggingFace | 7 | Week 7+ |
| Databases: SQL & MongoDB | 7 | Week 7+ *(minimal SQL/pgvector needed for RAG is taught directly inside Day 20, not deferred)* |
| Streamlit | 3 | Week 7+ *(both capstones use FastAPI/CLI instead for now)* |
| Speech AI | 7 | Week 7+ *(ScreenerAI's real job use case — picked up as soon as capacity allows after Day 39)* |

## Running in parallel (on my own)

**DSA** — ~100 LeetCode easy/medium. Arrays · strings · hashmaps · two pointers · sliding window · binary search · recursion · trees · BFS/DFS · basic DP.
Needed at roughly half of companies.

---

## The honest expectation

| Milestone | Where I'll be |
|---|---|
| **Day 39** | Interview-ready on the LLM/RAG/Agents core. Will pass many interviews, will fail some |
| **+2–3 weeks** (round 1 + round 2 deferred topics, as needed per target role) | Genuinely solid across the board |
| **Day 90** | Comfortably intermediate |

Start applying around **Day 28** — real interviews are the best practice.
