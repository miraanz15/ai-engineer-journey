# Deferred Topics — my second 6+ weeks

These are **not cancelled.** My senior reviewed the plan twice and both times said to focus on the core AI skills first — RAG, Agents (incl. subagents), Embeddings, LangGraph, LangChain, Transformers, LLM. Everything here is the next layer, and it matters — just not before that core is built properly.

## Round 1 — deployment-adjacent (deferred first restructuring)

| Topic | Hours | Why it waited | Learn it |
|---|---|---|---|
| `aws_deployment_cicd` | 15 | 58% of JDs, but I can deploy to Render/HF Spaces in 1 hr when I need to | **Right after Day 39 — highest value** |
| `system_design` | 11 | Interview *technique*, not a building skill. Needs every component learned first | Week 7–8, before serious interviewing |
| `observability_cost` | 3 | Evals matter more, and evals stayed in the plan | Week 7 |
| `security` | 6 | The basics stayed in Day 1 (secrets, `.env`) and Day 9 (prompt injection) | Week 8 |
| `production_ai_patterns` | 4 | Cannot be learned before building the thing they protect | Week 8 |
| `finetuning_lora` | 1 | ⚠️ The *"RAG vs fine-tuning"* **answer** stayed in Day 20. Only the hands-on part is here | Week 9+ |

## Round 2 — foundational ML/data topics (deferred second restructuring, after Day 1)

My senior's second review said these aren't needed to build RAG/Agents/LangChain/LangGraph specifically — they matter for a broader ML-generalist profile, but not for getting interview-ready on the LLM/Agentic AI core fastest.

| Topic | Hours | Why it waited | Learn it |
|---|---|---|---|
| `data_pandas_numpy` | 7 + ~2 | Not required by anything in the active plan; picked up in under a day whenever a future topic genuinely needs it. **Scope now includes data visualization (Matplotlib/Seaborn)** — this was a real gap caught during planning, since visualization wasn't named anywhere before, deferred or active | Whenever it's actually needed |
| `ml_foundations` | 14 | Classical ML (sklearn, bias-variance, metrics) isn't on the critical path to LLM/RAG/Agents | Week 7+, if targeting ML-generalist roles too |
| `deep_learning_pytorch` | 14 | Transformers (kept in the active plan) already covers the "why" under LLMs without a full PyTorch-from-scratch detour | Week 7+ |
| `nlp_huggingface` | 7 | Tokenization/embeddings basics needed for the core are taught directly inside Transformers/Embeddings instead | Week 7+ |
| `databases_sql_mongodb` | 7 | A **basic SQL layer** (SELECT/WHERE/JOIN/GROUP BY, schema basics) plus pgvector is taught directly inside RAG's own production day (Day 20), not as a separate topic. Only MongoDB and deeper SQL (transactions, advanced schema design) stay deferred here | Week 7+ |
| `streamlit` | 3 | Both capstones (DocBrain, ScreenerAI-Lite) use FastAPI/CLI instead for now | Week 7+ |
| `speech_ai` | 7 | ScreenerAI's real job use case (Whisper/TTS) — picked up as soon as capacity allows after Day 39 | Week 7+ |
| `llamaindex` | ~4 | Solves the same jobs as LangChain (document loading, RAG orchestration) — most teams pick one, not both. A short comparison (what it is, how it differs from LangChain, when a team picks it) stays inside the active LangChain topic; only hands-on LlamaIndex building is deferred here | Whenever it's actually needed |

## What stayed in the main plan anyway

| Kept where | Why |
|---|---|
| Secrets hygiene, `.env` → **Day 1** | Basic safety, costs 1 hour |
| Prompt injection → **Day 9** | Part of prompt engineering, always asked |
| *"RAG vs fine-tuning vs long context"* → **Day 20** | Asked in nearly every interview. 30 minutes. |
| Basic SQL layer + pgvector → **Day 20** | SELECT/WHERE/JOIN/GROUP BY/schema basics, plus using Postgres as a vector store for RAG — without a full Databases topic |

Each folder keeps its 8 files, ready to fill in when I get here.
