# Progress Log

One row per day. Fill in at 6:30pm before committing.

**Confidence:** 1 = no idea · 2 = lost · 3 = can do it with notes · 4 = can do it alone · 5 = can explain it in an interview with nothing in front of me

---

## Daily log

| Day | Date | Topic | Hours | Drill score | Confidence | Blockers / notes |
|---|---|---|---|---|---|---|
| 1 | 2026-11-16 | Environment · Git L1 · Docker concept | | | | Restarted from scratch this session (local git + GitHub repo both wiped and rebuilt); documentation rewritten to full exhaustive two-layer standard (rule 4g) |
| 2 | 2026-12-06 to 2026-12-10 | Python L1 | not tracked (spanned multiple sessions/days — scope grew well past a single day) | drill set written (`4_drills.md`, 15 drills + 💥 shell-globbing break-it drill); not yet scored live by Miraan | 4 (can do it alone, with some real debugging practice behind it) | Scope expanded hugely past the original 14-item checklist's expected size: Pydantic v2 alone covered 19 real sub-items, logging covered all 8 sub-items including RotatingFileHandler/propagation, decorators needed a full from-scratch 7-concept treatment because closures/stacking/decorator factories genuinely confused on first pass and needed repeated re-explanation. Contact Book CLI build completed — Miraan wrote it himself, hit and fixed 16 real bugs live (def/class mix-up, json.load/loads, json.dump/dumps, dict-vs-attribute access, .toLower()/.contains() from other languages), all documented as Live Practice Log entries. Black formatter + JSON format-on-save set up in VS Code. Day 2 marked complete. Live "answered aloud" interview-Q&A drilling (18 Q&A written, not yet drilled aloud) and formal drill scoring are the only pieces not yet done — can happen at the start of Day 3's revision block instead of blocking Day 2's close-out.
| 3 | 2026-12-11 to 2026-12-12 | 🔁 Review + Integration 1 + Mock #1 | not tracked | n/a (integration build, not a drill set) | 4 (built it himself, fixed all 9 real bugs with guidance, no answers given directly) | Full cumulative revision (88 cards) was explicitly skipped by Miraan's choice, not done. Integration project (Data Cleaning Tool) completed and verified — combined Pydantic v2 + argparse + logging + JSON I/O + a new whole-record deduplication technique (`json.dumps(sort_keys=True)`) correctly. 9 real bugs hit and fixed live, documented as Mistakes 19–27. **Mock Interview #1 (Python · Git) not yet done** — still open. |
| 4 | | ⭐ Transformers L1 — architecture | | | | |
| 5 | | ⭐ Transformers L2 — internals & real model | | | | |
| 6 | | 🔁 Review + Mock #2 | | | | |
| 7 | | ⭐ LLM Fundamentals L1 | | | | |
| 8 | | APIs · HTTP · Postman L1 · Groq | | | | |
| 9 | | Prompt Engineering L1 | | | | |
| 10 | | Structured Output L1 + Testing L1 | | | | |
| 11 | | 🔁 Review + Integration 2 + Mock #3 | | | | |
| 12 | | Doc Ingestion L1 (no Streamlit yet) | | | | |
| 13 | | ⭐ Embeddings & Vector DBs L1 | | | | |
| 14 | | ⭐ Embeddings L2 + LLM L2 + Prompting L2 + Structured L2 | | | | |
| 15 | | ⭐⭐⭐ RAG L1 Pt1 — pipeline | | | | |
| 16 | | ⭐⭐⭐ RAG L1 Pt2 — chunking | | | | |
| 17 | | ⭐⭐⭐ RAG L1 Pt3 — citations + grounding (no Streamlit) | | | | |
| 18 | | ⭐ Evals L1 | | | | |
| 19 | | ⭐⭐⭐ RAG L2 Pt1 — hybrid + rerank | | | | |
| 20 | | ⭐⭐⭐ RAG L2 Pt2 — pgvector · RAG vs fine-tuning | | | | |
| 21 | | 🆕 ⭐⭐⭐ RAG L2 Pt3 — agentic RAG & production hardening | | | | |
| 22 | | 🏆 CAPSTONE 1 DocBrain + Mock #4 | | | | |
| 23 | | Tools & Function Calling L1 | | | | |
| 24 | | ⭐⭐⭐ Agents L1 Pt1 — ReAct loop | | | | |
| 25 | | ⭐⭐⭐ Agents L1 Pt2 — memory & cost | | | | |
| 26 | | ⭐⭐⭐ Agents L2 — planning & context | | | | |
| 27 | | 🆕 ⭐⭐⭐ Agents — hand-built supervisor + subagents | | | | |
| 28 | | LangChain L1 — LCEL | | | | |
| 29 | | LangChain L2 — retrievers & tools | | | | |
| 30 | | ⭐⭐ LangGraph L1 — state & cycles | | | | |
| 31 | | ⭐⭐ LangGraph L2 Pt1 — HITL & self-correction | | | | |
| 32 | | ⭐⭐ LangGraph L2 Pt2 — subagents (framework version) | | | | |
| 33 | | MCP L1 + L2 + Mock #5 | | | | |
| 34 | | ⭐ Evals L2 | | | | |
| 35 | | FastAPI L1 | | | | |
| 36 | | FastAPI L2 + Flask + Testing L2 + APIs L2 + Python L2 | | | | |
| 37 | | Docker L2 + Git L2 (teams) | | | | |
| 38 | | 🏆 CAPSTONE 2 ScreenerAI-Lite (no Whisper/TTS/Streamlit yet) | | | | |
| 39 | | Mock #6 #7 #8 + portfolio | | | | |

---

## Mock interview scores

| # | Day | Focus | Score | Weakest area |
|---|---|---|---|---|
| 1 | 3 | Python · Git | | |
| 2 | 6 | **Transformers** | | |
| 3 | 11 | LLM · prompting · structured output | | |
| 4 | 22 | **RAG end to end** + evals | | |
| 5 | 33 | **Agents · LangGraph · subagents (both versions)** | | |
| 6 | 39 | Full technical sweep | | |
| 7 | 39 | My capstones, defended | | |
| 8 | 39 | Rapid fire — the core-seven gate | | |

**Target: ≥70% by Day 22 · ≥80% by Day 39**

---

## Plan changes log

- **2026-11-16, mid-Day-1:** added rule 1b (two-layer explanation) and rule 8b (same-day revision) to `CLAUDE.md`.
- **2026-11-16, end-of-Day-1:** added rule 4g (exhaustive documentation, every file, two-layer in writing) to `CLAUDE.md`; merged rule 8b into an active read-through of the day's own files instead of a separate flashcard-only pass.
- **2026-11-16, after Day 1:** second senior review — removed Jupyter/Pandas/NumPy, ML Foundations, Deep Learning & PyTorch, NLP & HuggingFace, Databases (SQL & MongoDB), Streamlit, Speech AI to `_later/`. Plan shortened from 45 → 39 days. Freed time reinvested: +1 day into RAG (agentic RAG/production hardening), +1 day into Agents (hand-built supervisor + subagent pattern, before LangGraph teaches the framework version). Topic folders renumbered 00–18 in new learning order.

---

## Rules I agreed to

- Under 70% on a drill → slow down and re-teach. Never push on.
- Never inflate a score. A soft score now is a failed interview later.
- Anything still at confidence ≤3 by Day 33 gets extra time in Day 39 prep.
