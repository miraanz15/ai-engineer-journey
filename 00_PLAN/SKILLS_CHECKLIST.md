# Skills Checklist — 19 active topics, in learning order

⭐ = core, do not rush · 💥 = a "break it on purpose" drill exists for this

**Progress:** 2 / 19 topics complete (Day 1 + Day 2 done)

---

# PHASE 1 — FOUNDATION (Days 1–3)

## 00 · Environment, Git & GitHub — L1 `Day 1`
- [x] Python 3.11+ confirmed (3.13.5), VS Code
- [x] Terminal basics
- [x] venv — create, activate, why it exists
- [x] pip: install, list, freeze, `requirements.txt` — proven with a full destroy-and-rebuild test
- [x] `.env` + `python-dotenv`; `.gitignore` — incl. the "must exist before first commit" rule, proven live (ordering + a real `load_dotenv()`/`os.getenv()` read-in test)
- [x] Why version control exists
- [x] `git init` `status` `add` `commit` `log` `diff`
- [x] The three rooms: working area → staging → repository
- [x] Good commit messages — practiced, got feedback (specific + descriptive is good; imperative mood + under 50 chars is the common convention)
- [x] `branch` `switch` `merge` — incl. `switch -c` shortcut, `branch -d`, and renaming `master`→`main`
- [x] 💥 Merge conflicts — caused and resolved for real, plus a fast-forward and a clean three-way merge both proven live
- [x] `remote add` `push` `pull` `clone` — all four done hands-on, incl. a real second clone
- [x] `fetch` vs `pull` — done hands-on via a real second clone, both ways (proved `fetch` alone doesn't move `main`, only `origin/main`)
- [x] Undo: `restore` `restore --staged` `reset --soft` · `git revert` · full stash toolkit (push/show/apply/pop/drop) — all proven live, incl. the reset-vs-revert safety distinction
- [x] `HEAD`, detached HEAD (risk + fix both proven live) · `git blame` · tags (lightweight + annotated, pushed with `--tags`)
- [x] GitHub: real repo created, real first push, under own identity — verified live (HTTP 200)
- [x] Docker concept: image vs container, daemon vs CLI, venv-vs-Docker scope — proven live via `hello-world`'s own output describing the client/daemon flow
- [x] Run MongoDB in Docker — pulled, ran detached, verified port mapping, stopped/started, confirmed same container ID survives restart; plus `rm`/`rm -f`, `images`/`rmi` (both safety refusals triggered on purpose), and `logs`

## 01 · Python for AI `Day 2`
- [x] Data types; list / tuple / dict / set — when to use each
- [x] Control flow; functions (`*args`, `**kwargs`, defaults)
- [x] ⭐ **DSA-useful builtins & string methods**: `map()`, `chr()`/`ord()`, `print(..., end="")`, `str.split()`/`str.split(sep)`, `str.join()`, `sorted()` + `sorted(key=..., reverse=...)`, `min()`/`max()` + with `key=`, `any()`/`all()`, `sum()`, slicing incl. reverse (`s[::-1]`), `.strip()`/`.replace()`/`.find()`/`.startswith()`/`.endswith()`, `.isdigit()`/`.isalpha()`/`.isupper()`/`.islower()`, tuple/multiple unpacking (`a, b = 1, 2`; `a, *rest = [1,2,3]`)
- [x] ⭐ **`collections` module (DSA workhorses)**: `Counter` (frequency counting), `defaultdict` (no KeyError on missing keys), `deque` (O(1) append/pop from both ends — used for BFS/sliding window)
- [x] ⭐ **Dict/list manipulation patterns for frequency-counting problems**: building a frequency dict by hand (`freq = {}`, `freq[key] = freq.get(key, 0) + 1`) vs `Counter`; list multiplication/repetition (`[x] * n` → `x` repeated `n` times, e.g. `[7] * 3` → `[7, 7, 7]`); `del` keyword — deleting a dict key (`del freq[key]`, raises `KeyError` if missing) vs deleting a list item by index (`del my_list[i]`); the nuance that `sorted(some_dict)` sorts and returns the **keys only** (as a list), leaving the dict itself unchanged — `sorted(some_dict.items())` is needed to sort by value instead
- [x] f-strings; list & dict comprehensions
- [x] Classes/OOP: `__init__`, `self`, methods, inheritance
- [x] Modules, imports, `if __name__ == "__main__"`
- [x] File I/O: `open`, `with`, `pathlib`; JSON `dumps`/`loads`
- [x] Exceptions: try/except/finally, `raise`, custom exception classes
- [x] Type hints: `str`, `list[str]`, `Optional`
- [x] ⭐ **Pydantic v2**: `BaseModel`, `Field`, validators, nested models — full 19-item depth: BaseModel, coercion, required/optional, `Field()`, special types, List/Dict, `Annotated`, `@field_validator`/`@model_validator` (all modes), `@computed_field`, nested models, serialization, `ConfigDict`, v1-vs-v2 naming, discriminated unions, `model_json_schema()`, `TypeAdapter`
- [x] `logging` (never `print` in real code) — levels, `basicConfig` vs `getLogger(__name__)`, level filtering, handlers + `Formatter`, exception logging, propagation, `RotatingFileHandler`
- [x] `argparse`; decorators (read-level); `os.getenv` — decorators taught to full depth (closures, factories, stacking, `functools.wraps`), not just read-level
- [ ] **L2 `Day 36`:** async/await, dependency injection, testability

---

# PHASE 2 — HOW LLMs WORK (Days 4–6)

## 02 · ⭐ TRANSFORMERS `Days 4–5` — *senior-flagged core*

### Day 4 — Neural network fundamentals (short primer, required before architecture) + Architecture
- [ ] ⭐ **What a neuron and a layer actually are** — weighted sum + bias + activation function, plain English then maths
- [ ] **Forward pass** — how input turns into output, layer by layer
- [ ] **Loss function** — how the model measures "how wrong was I?" (just enough to understand training talk, not every loss type)
- [ ] ⭐ **Gradient descent** — the "walk downhill to lower the loss" intuition
- [ ] ⭐ **Backpropagation** — the chain-rule intuition for how the error signal flows backward to update every weight (conceptual, not derived by hand)
- [ ] Why this matters: every "the model was trained on X" / "gradients" / "loss converged" sentence you'll hear about LLMs assumes this
- [ ] The problem before transformers: RNNs, LSTMs, and why they failed
- [ ] ⭐ **"Attention Is All You Need"** — what changed in 2017
- [ ] ⭐ **What attention actually is** — plain English, then maths
- [ ] **Query, Key, Value** — the library analogy
- [ ] Scaled dot-product attention, step by step
- [ ] 💥 Compute attention for 4 words **by hand on paper**, then in NumPy
- [ ] **Multi-head attention** — why more than one head
- [ ] Self-attention vs cross-attention
- [ ] **Positional encoding** — why transformers need it at all
- [ ] Feed-forward layers; residual connections; layer normalisation
- [ ] Putting one full block together

### Day 5 — Internals & the real thing
- [ ] **Encoder vs decoder vs encoder-decoder** — BERT vs GPT vs T5
- [ ] ⭐ Why GPT is **decoder-only** and what that means
- [ ] **Causal / masked attention** — why a model can't see the future
- [ ] Stacking layers — what each layer learns
- [ ] The output head: logits → softmax → next token
- [ ] **Sampling**: greedy vs top-k vs top-p vs temperature *(connects to Day 7)*
- [ ] Context window — **where the limit physically comes from** (O(n²) attention)
- [ ] KV cache — why generation speeds up after the first token
- [ ] Attention variants (awareness): flash attention, sliding window, MoE
- [ ] 💥 Load a real HF model, print its layers, inspect attention weights
- [ ] ⭐ **Explain a transformer in 2 minutes with no notes**

---

# PHASE 3 — LLM CORE (Days 7–11)

## 03 · ⭐ LLM Fundamentals `Day 7` (L1) · `Day 14` (L2)

### L1 `Day 7`
- [ ] What an LLM is — now that I know transformers
- [ ] ⭐ **Tokens** & tokenization — why you pay per token
- [ ] ⭐ **Context window** — what fits, what gets cut, where the limit comes from
- [ ] Parameters (7B / 70B) — what the number means
- [ ] **Pre-training → instruction tuning → RLHF** (incl. **self-supervised learning** — what makes pre-training possible without labelled data)
- [ ] ⭐ **Temperature**, top_p, top_k — connected back to Day 5 sampling
- [ ] `max_tokens`; stop sequences
- [ ] Roles: system / user / assistant
- [ ] ⭐ **How "memory" really works** — history is re-sent every time
- [ ] Streaming vs non-streaming
- [ ] ⭐ **Hallucination** — what & why, from first principles
- [ ] 💥 Make it hallucinate on purpose, then stop it
- [ ] 💥 Overflow the context window and watch what breaks
- [ ] Knowledge cutoff; token cost math — estimate a monthly bill
- [ ] Open-weight vs closed; choosing a model (speed vs quality vs cost)
- [ ] Basic interview definitions (one line each, no hands-on build): **Reasoning model** (o1/o3-style — "thinks" with extra hidden steps before answering, slower + costlier but better on hard logic/math) · **Small Language Model (SLM)** — small parameter count, runs on-device/cheap, less capable · **Multi-modal model** — takes more than just text (image/audio/video too) · **Distillation** — training a small "student" model to copy a big "teacher" model's behaviour, cheaper to run · **Quantization** — shrinking a model's numbers (e.g. 32-bit → 4-bit) to make it smaller/faster, small accuracy trade-off

### L2 `Day 14`
- [ ] Context-window management & history trimming strategies
- [ ] ⭐ **Model routing** — cheap model first, expensive only when needed
- [ ] Streaming internals (SSE, chunk assembly)
- [ ] Caching: exact + **semantic cache** — and **Redis** as the real tool behind it (key-value store, TTL expiry, why it's fast — in-memory)
- [ ] ⭐ **LLM gateways** — a single layer in front of multiple providers that does routing, fallback, and cost tracking for you (e.g. LiteLLM-style); how this differs from writing your own multi-provider abstraction by hand
- [ ] Multi-provider abstraction; handling provider outages
- [ ] Token budgeting in a real app; measuring cost per request

## 04 · APIs, HTTP & Postman `Day 8`
- [ ] What an API is; client–server
- [ ] Methods: GET POST PUT PATCH DELETE
- [ ] Status codes: 200 201 400 401 403 404 **429** 500 503
- [ ] Headers; `Authorization: Bearer`; query vs path vs body; JSON; REST
- [ ] `requests` library; `curl` basics
- [ ] **Groq API**: key, first call, SDK, streaming
- [ ] OpenAI-compatible clients — swapping `base_url`
- [ ] ⭐ **Multi-provider pass** — same request/response pattern, three more providers: **Gemini** SDK (one call + one streaming call) · **Claude (Anthropic) SDK** (one call + one streaming call) · **Local model via Ollama** (install, pull a small model e.g. `llama3.2:1b`, call it locally, no API key/cost) — proves the "pattern transfers across providers" claim, not just Groq
- [ ] Lazy singleton client with timeout + max_retries
- [ ] 💥 Send a bad API key; trigger a 429; force a timeout
- [ ] Rate limits; retries + exponential backoff (`tenacity`)
- [ ] **Postman**: collections, environments, variables
- [ ] **L2 `Day 36`**

## 05 · Prompt Engineering `Day 9` (L1) · `Day 14` (L2)

### L1 `Day 9`
- [ ] ⭐ **Prompt anatomy** — the named parts of a good prompt: instruction/task, context, input data, output-format spec, role/persona, examples (few-shot) — taught first, as the map everything else below fits into
- [ ] ⭐ Zero-shot · **Few-shot** · **Chain-of-Thought**
- [ ] Role / persona prompting; delimiters (XML tags, `###`)
- [ ] Specifying output format; clarity & specificity
- [ ] Positive vs negative instructions
- [ ] **BAD/GOOD contrast pairs** *(ScreenerAI pattern)*
- [ ] Prompt templates with variables; prompt chaining
- [ ] System prompt design; guardrails in prompts
- [ ] ⭐ **Prompt injection** — attack & defence
- [ ] 💥 Write an injection that defeats my own system prompt, then block it
- [ ] The 6 most common prompt mistakes

### L2 `Day 14`
- [ ] ⭐ **Prompts as versioned Python modules**, not inline strings
- [ ] ⭐ **Pre-flight validation** — raise before you spend money
- [ ] Difficulty calibration ladders *(ScreenerAI)*
- [ ] Prompt versioning + **A/B testing with real metrics**
- [ ] Defence in depth against injection

## 06 · Structured Output `Day 10`
- [ ] Why JSON output matters; prompting for JSON (and why it's fragile)
- [ ] **JSON mode / `response_format`**
- [ ] ⭐ **Pydantic schema → guaranteed structure**
- [ ] 💥 Force invalid JSON, then make the code survive it
- [ ] Retry-on-validation-failure loop
- [ ] Enums & constrained choices; nested structures
- [ ] Tolerant schemas (`extra="allow"`) *(ScreenerAI)*
- [ ] Robust free-text parsers (strip numbering, enforce counts)
- [ ] Output schema vs function schema
- [ ] **L2 `Day 14`**

## 17 · Testing — L1 `Day 10`
- [ ] What a test is; `pytest` basics; `assert`
- [ ] First test on the extractor

---

# PHASE 4 — DATA LAYER (Days 12–14)

## 07 · Document Ingestion `Day 12`
- [ ] Why AI engineers load documents — building RAG corpora
- [ ] ⭐ **PDF extraction with `pdfplumber`**
- [ ] 💥 Try a scanned PDF and watch it fail — then know why
- [ ] ⭐ **OCR** (`pytesseract` or similar) — the actual fix for the scanned-PDF failure above: turn a scanned image into real text before chunking it
- [ ] **BeautifulSoup4**: `find`, `find_all`, `get_text`
- [ ] `requests` + User-Agent + encoding fixes
- [ ] Markdown / CSV / DOCX loaders
- [ ] Cleaning text: whitespace, zero-width chars, boilerplate
- [ ] Normalising to one flat schema; deduplication
- [ ] `robots.txt`, ToS & licensing risk
- [ ] **L2 `Day 20`:** incremental re-indexing *(no Streamlit UI this round — output via CLI/FastAPI; UI layer picked up when Streamlit is taught later)*

## 08 · ⭐ Embeddings & Vector DBs `Day 13` (L1) · `Day 14` (L2)

### L1 `Day 13`
- [ ] ⭐ **What an embedding is** — now that I know transformers
- [ ] Where embeddings come from inside a model
- [ ] Vectors & dimensions; semantic vs keyword search
- [ ] ⭐ **Cosine similarity**, dot product, Euclidean distance — and when each differs
- [ ] Normalisation — why cosine ≈ dot product on normalised vectors
- [ ] Embedding models; `sentence-transformers` + `all-MiniLM-L6-v2`
- [ ] Choosing an embedding model: size vs quality vs speed
- [ ] 💥 Embed Hindi with an English model, watch quality drop
- [ ] What a **vector database** is; why a normal DB won't do
- [ ] **ChromaDB**: client, collection, `add`, `query`, persistence
- [ ] Metadata + filtering; top-k; similarity thresholds

### L2 `Day 14`
- [ ] ⭐ **ANN vs exact search** — the speed/accuracy trade-off
- [ ] **HNSW** — how it actually works; `ef_search`, `M`
- [ ] IVF, product quantization (awareness)
- [ ] Tuning index parameters and measuring the effect
- [ ] Landscape: Pinecone vs FAISS vs Chroma vs Weaviate vs Qdrant vs pgvector
- [ ] Embedding drift; re-embedding when you change models
- [ ] Multi-vector & late-interaction retrieval (awareness: ColBERT)

---

# PHASE 5 — ⭐⭐⭐ RAG (Days 15–22) — *the #1 skill, 8 days*

## 09 · RAG — Day 15: the pipeline
- [ ] ⭐ What RAG is — **open-book exam** analogy
- [ ] ⭐⭐ **RAG vs fine-tuning vs long context** *(asked in nearly every interview)*
- [ ] The full architecture: load → chunk → embed → store → retrieve → augment → generate
- [ ] Indexing time vs query time — the two separate pipelines
- [ ] Build one end to end, start to finish
- [ ] 💥 Ask something not in the docs, watch it invent an answer

## 09 · RAG — Day 16: chunking
- [ ] ⭐ **Chunking strategies**: fixed · sentence · recursive · semantic · document-structure
- [ ] ⭐ **Chunk size & overlap** — how to actually choose (256–512 tokens, 10–20%)
- [ ] Token-based vs character-based chunking
- [ ] Metadata on chunks — what to attach and why
- [ ] 💥 Compare 4 chunking strategies on the same corpus, measure the difference
- [ ] 💥 Set overlap to 0% then 50%, see what breaks
- [ ] Handling tables, code blocks, headers

## 09 · RAG — Day 17: quality & trust
- [ ] Prompt augmentation / context stuffing
- [ ] ⭐ **Citations & source attribution**
- [ ] ⭐ **Grounding guard** — making it say *"I don't know"*
- [ ] Confidence gate on retrieval score
- [ ] "Lost in the middle" — where in the context the model actually looks
- [ ] Context ordering — best chunk first or last?
- [ ] ⭐ **Debugging retrieval** — always print what came back
- [ ] The 6 ways RAG fails and how to spot each

## 15 · ⭐ Evals — L1 `Day 18`
- [ ] Why you must measure, not guess
- [ ] ⭐ Building a **golden dataset** from your own documents
- [ ] Deterministic checks: contains, regex, valid JSON, length
- [ ] Retrieval metrics: hit rate, MRR, recall@k
- [ ] Generation checks: did it use the context? did it cite?
- [ ] 💥 Sabotage retrieval, watch the scores drop
- [ ] Building a repeatable eval harness

## 09 · RAG — Day 19: better retrieval
- [ ] ⭐⭐ **Hybrid search** (BM25 + vector) + **Reciprocal Rank Fusion**
- [ ] Why keyword search still matters (names, IDs, codes)
- [ ] ⭐⭐ **Reranking** with a cross-encoder — bi-encoder vs cross-encoder
- [ ] Two-stage retrieval: retrieve wide, rerank narrow
- [ ] Measuring the gain vs the latency cost
- [ ] 💥 Rerank with the wrong model, watch quality drop

## 09 · RAG — Day 20: production
- [ ] ⭐ Query transformation: rewriting, **HyDE**, multi-query
- [ ] Metadata filtering & self-query
- [ ] ⭐ **Basic SQL layer** (taught here, not deferred): `SELECT`/`INSERT`/`UPDATE`/`DELETE`; `WHERE` filtering; `ORDER BY`/`LIMIT`; `JOIN` (inner/left) across two tables; `GROUP BY` + aggregates (`COUNT`/`SUM`/`AVG`); primary vs foreign key, basic schema design for a chat-history + documents table
- [ ] **Postgres + pgvector**: `vector` column, HNSW index, `<->` `<=>` — building on the basic SQL layer above
- [ ] Migrating Chroma → pgvector, verifying identical results
- [ ] ⭐ **Tuning chunk size using evals, not vibes**
- [ ] 📌 **Fine-tuning concept (30 min)** — LoRA/QLoRA, and *"prompt → RAG → fine-tune, in that order"*

## 🆕 09 · RAG — Day 21: agentic RAG & production hardening
- [ ] ⭐ **Agentic RAG** — the agent decides when and what to retrieve
- [ ] Multi-hop questions
- [ ] Index updates, deletions, incremental re-indexing
- [ ] Multi-tenant RAG (per-user isolation)
- [ ] ⭐ **Corrective RAG (CRAG)** — grade retrieved chunks, and if they're bad, fall back to a different source (e.g. web search) instead of answering from weak context
- [ ] ⭐ **Self-RAG** — the model decides for itself, mid-generation, whether it needs to retrieve, and critiques its own draft answer against the retrieved context before finalizing
- [ ] End-to-end cost & latency of a RAG request
- [ ] Review all of RAG Days 15–20 against this day's harder questions

---

# PHASE 6 — ⭐⭐⭐ AGENTS (Days 23–27)

## 10 · Tools & Function Calling `Day 23`
- [ ] What function / tool calling is — the bridge from GenAI to Agentic AI
- [ ] Tool schema (JSON Schema); writing good tool descriptions
- [ ] 💥 Vague vs precise description — measure call accuracy
- [ ] `tool_choice`: auto / required / none
- [ ] ⭐ **The full round trip**: model → tool_call → execute → return → answer
- [ ] Multiple tools; parallel tool calls
- [ ] 💥 Make a tool raise an error, handle it gracefully
- [ ] Tool design: granularity, naming, when a tool is too broad
- [ ] Tool result formatting — what the model can actually use

## 11 · ⭐ Agents & Agentic AI — Day 24: the loop
- [ ] ⭐ **GenAI vs Agentic AI** — ask-and-stop vs plan-act-observe-repeat
- [ ] What an AI agent is (vs a chain / workflow)
- [ ] ⭐⭐ **ReAct loop**: Thought → Action → Observation → repeat
- [ ] The agent's system prompt & scratchpad
- [ ] Trace a ReAct loop on paper before coding it
- [ ] **Write the whole loop by hand, no framework**
- [ ] 💥 Remove the max-iteration cap, watch it loop forever, then cap it

## 11 · Agents — Day 25: memory, control, cost
- [ ] **Memory architectures**: short-term (scratchpad) · long-term (vector) · episodic · semantic
- [ ] Conversation summarisation when history overflows
- [ ] Stopping conditions; max iterations; timeouts
- [ ] 💥 Give the agent a tool that always fails — recovery behaviour
- [ ] Error handling and retries inside the loop
- [ ] ⭐ **Cost control** — token burn in agent loops, and how to cap it
- [ ] Latency: why agents feel slow and what to do

## 11 · Agents — Day 26: planning & context
- [ ] ⭐ **Planning patterns**: ReAct · Plan-and-Execute · Reflexion · Tree-of-Thought
- [ ] Self-reflection / self-correction
- [ ] ⭐⭐ **Context engineering** — what goes in the window, what gets summarised, what gets dropped
- [ ] Tool selection when you have 20 tools (retrieval over tools)
- [ ] ⭐ **Guardrails & permissions** — least-privilege tools, approval gates
- [ ] ⭐⭐ **When NOT to use an agent**
- [ ] Agent failure modes and how to debug a bad run

## 🆕 11 · Agents — Day 27: hand-built subagents, before any framework
- [ ] ⭐⭐ **Subagents** — a supervisor delegating to specialised children, same idea LangGraph will later give a framework for
- [ ] Writing a **supervisor agent by hand** that decides which specialised sub-agent handles a task
- [ ] Writing 2–3 small specialised sub-agents by hand (e.g. a "research" one, a "writer" one)
- [ ] Passing results back up to the supervisor; combining them into a final answer
- [ ] Shared vs isolated state/memory between the supervisor and its sub-agents
- [ ] ⭐ **When a subagent helps vs when it just adds cost and latency**
- [ ] 💥 Run the same task with 1 agent vs 3 — compare cost and time, by hand, with real numbers
- [ ] ⭐⭐ **When one agent beats five**

---

# PHASE 7 — FRAMEWORKS (Days 28–33)

## 12 · LangChain `Days 28–29`

### Day 28 — core
- [ ] Why frameworks exist; the ecosystem map
- [ ] 📌 **LangChain vs LlamaIndex (short)** — both solve document loading + RAG orchestration; LlamaIndex leans more "data framework for retrieval," LangChain leans more "general LLM app framework" (chains, agents, tools too). Most teams pick one, not both. No hands-on LlamaIndex build here — just the comparison, so the question "why LangChain and not LlamaIndex?" has a real answer
- [ ] ⭐ **LCEL** and the pipe `|`
- [ ] Runnables: `invoke` `batch` `stream` `astream`
- [ ] ChatModels & messages; `ChatPromptTemplate`, `MessagesPlaceholder`
- [ ] Output parsers: `StrOutputParser`, `PydanticOutputParser`, `JsonOutputParser`
- [ ] 💥 Feed a malformed output into a parser, handle it
- [ ] Custom runnables: `RunnableLambda`, `RunnableParallel`, `RunnablePassthrough`

### Day 29 — retrieval & tools
- [ ] Document loaders; **`RecursiveCharacterTextSplitter`**
- [ ] Embeddings & vector-store wrappers
- [ ] ⭐ **Retrievers**: `as_retriever`, `search_type`, `k`, **MMR**
- [ ] Retrieval chain / stuff-documents chain
- [ ] Memory & history trimming
- [ ] `@tool` decorator; LangChain agents; callbacks; streaming
- [ ] 💥 Swap the vector store without touching the chain
- [ ] ⭐ **When LangChain is overkill** — and what it costs you

## 13 · ⭐⭐ LangGraph & Multi-Agent `Days 30–32`

### Day 30 — the graph
- [ ] Why LangGraph exists (LangChain agents were hard to control)
- [ ] Graph vs chain
- [ ] ⭐ **State** (TypedDict / Pydantic), reducers, `Annotated`
- [ ] **Nodes**; **edges**; ⭐ **conditional edges**; `START` / `END`
- [ ] Compile & invoke; `stream` vs `invoke`
- [ ] ⭐⭐ **Cycles / loops** — the whole point of LangGraph
- [ ] 💥 Create an infinite loop, then add the recursion limit

### Day 31 — control & reliability
- [ ] ⭐ **Checkpointing & persistence** (threads, `MemorySaver`)
- [ ] Resuming a run after a crash
- [ ] ⭐ **Human-in-the-loop / interrupts** — approval before a destructive action
- [ ] Streaming graph events; `astream_events`
- [ ] ⭐ **Reflection / self-correction pattern**
- [ ] ⭐ **Corrective RAG (CRAG)** — grade retrieval, rewrite query, retry
- [ ] Debugging a graph run; visualising the graph

### Day 32 — multi-agent & subagents (the framework version)
- [ ] ⭐ **Patterns**: supervisor · hierarchical · sequential pipeline · network
- [ ] ⭐⭐ **Subagents in LangGraph** — compare directly against Day 27's hand-built version: what the framework now does FOR you
- [ ] **Subgraphs** in LangGraph
- [ ] Agent **handoffs** and communication protocols
- [ ] Shared vs isolated state between agents
- [ ] CrewAI (1 hr): Agent, Task, Crew, Process — enough to discuss it
- [ ] ⭐⭐ Re-confirm: **when one agent beats five** — same question as Day 27, now answered with a framework available too

## 14 · MCP `Day 33`
- [ ] What MCP is ("USB-C for AI tools") & the problem it solves
- [ ] Architecture: host, client, server
- [ ] Primitives: tools, resources, prompts
- [ ] Transports: stdio vs HTTP/SSE
- [ ] Build a simple MCP server in Python
- [ ] Connect it to a client
- [ ] MCP vs plain function calling; security considerations

---

# PHASE 8 — MEASURE & SHIP (Days 34–39)

## 15 · ⭐ Evals — L2 `Day 34`
- [ ] ⭐⭐ **LLM-as-a-judge** and its biases (position, verbosity, self-preference)
- [ ] **Calibration anchors in rubrics** ("9–10 should be rare") *(ScreenerAI)*
- [ ] Decoupling scoring dimensions *(ScreenerAI)*
- [ ] ⭐⭐ **RAG metrics**: faithfulness · answer relevance · context precision · context recall
- [ ] **RAGAS** library, hands-on
- [ ] Hallucination detection
- [ ] ⭐ **Agent evals**: trajectory scoring · tool-call correctness · task completion
- [ ] Regression testing prompts; A/B testing
- [ ] Offline vs online eval; human eval

## 16 · FastAPI & Flask `Day 35`
- [ ] ASGI vs WSGI; routes; path & query params
- [ ] ⭐ **Pydantic request/response models**; `response_model`
- [ ] ⭐ **Async endpoints — when `async` helps and when it hurts**
- [ ] 💥 Put a blocking call in an async endpoint, watch throughput collapse
- [ ] ⭐ **Dependency injection (`Depends`)**; middleware; **CORS**
- [ ] ⭐ **API authentication**: API keys (header-based), JWT (what it is, verifying one in a dependency) — securing your own endpoints
- [ ] **WebSockets** — bidirectional real-time connection; when to use it over SSE (SSE: server→client only, simpler; WebSockets: both directions, needed for things like live chat where the client also sends mid-stream)
- [ ] Exception hierarchy → HTTP status mapping *(ScreenerAI)*
- [ ] Background tasks; ⭐ **streaming responses / SSE** for LLM tokens
- [ ] File upload; `/docs` + OpenAPI; routers & project structure
- [ ] `uvicorn`; `pydantic-settings`; health checks
- [ ] **L2 `Day 36`:** async · DI · SSE deep dive + **Flask (2 hrs, read-level):** app factory + Blueprints, `before_request`, `errorhandler`, Gunicorn — enough to work on ScreenerAI

## 17 · Testing — L2 `Day 36`
- [ ] Fixtures, `parametrize`, `monkeypatch`, `unittest.mock`
- [ ] ⭐⭐ **Mocking the LLM call** so tests are fast & deterministic
- [ ] Dependency injection for testability
- [ ] `TestClient` for FastAPI; test pyramid; coverage
- [ ] ⭐ **What to test in an AI app**: prompt builders, parsers, fallback branches
- [ ] Postman tests + Newman

## 18 · Docker — L2 `Day 37`
- [ ] Dockerfile: `FROM` `WORKDIR` `COPY` `RUN` `CMD` `ENTRYPOINT` `EXPOSE` `ENV`
- [ ] ⭐ **Layers & build cache** — reorder and halve the rebuild time
- [ ] Installing heavy ML deps efficiently *(ScreenerAI)*
- [ ] 💥 Forget `.dockerignore`, watch the image balloon
- [ ] Core commands; port mapping; **volumes**
- [ ] Caching model downloads with a volume *(ScreenerAI)*
- [ ] Secrets in containers; **multi-stage builds**; image size
- [ ] ⭐ **docker-compose**: services, `depends_on`, networks, volumes
- [ ] Service-to-service calls by container name
- [ ] The 5 Docker errors I will actually hit

## 00 · Git for TEAMS & ORGANISATIONS — L2 `Day 37`
*Day 1 was Git for working alone. This is Git for working with other people.*

### Branching strategies
- [ ] Why teams need a strategy at all
- [ ] **GitHub Flow** — one `main`, short-lived feature branches
- [ ] **Git Flow** — `main` / `develop` / `feature` / `release` / `hotfix`
- [ ] **Trunk-based development** — and why big teams move to it
- [ ] Branch naming conventions; short-lived vs long-lived branches

### Pull Requests
- [ ] ⭐ Opening a good PR: title, description, what/why
- [ ] Draft PRs; linking a PR to a ticket
- [ ] Keeping PRs small — why a 1,000-line PR never gets reviewed properly
- [ ] ⭐⭐ **Reviewing someone else's code** — what to look for, how to comment kindly
- [ ] Requesting changes vs approving vs commenting
- [ ] Responding to review comments; re-requesting review

### Merging
- [ ] ⭐ **Merge commit vs Squash merge vs Rebase merge**
- [ ] ⭐⭐ **`merge` vs `rebase`** — the real difference, with diagrams
- [ ] ⚠️ The golden rule: **never rebase a branch others are using**
- [ ] `git pull --rebase`; fast-forward vs no-ff

### Shared repos
- [ ] ⭐ Keeping your branch up to date with `main`
- [ ] ⭐ Resolving conflicts in a team setting (and how to avoid them)
- [ ] Protected branches; `CODEOWNERS`; required reviews & CI checks
- [ ] Forks vs branches; syncing a fork

### History & recovery
- [ ] ⭐ **`git reflog`** — recovering work you thought you destroyed
- [ ] ⭐ **`git cherry-pick`**; `git bisect`
- [ ] `git rebase -i` — squash, reword, drop, reorder
- [ ] `--amend` and when not to; `revert` on a shared branch
- [ ] ⚠️ `--force` vs `--force-with-lease`

### Conventions & secrets
- [ ] ⭐ **Conventional Commits** (`feat:`, `fix:`, `chore:`)
- [ ] Tags & **semantic versioning**; GitHub Releases
- [ ] `pre-commit` hooks; `.gitattributes`; Git LFS (awareness)
- [ ] ⭐ **`git rm --cached`** — and why `.gitignore` alone does NOT remove a committed secret
- [ ] ⚠️ **Applied to the real ScreenerAI repo** and its committed `.env`

---

# PROJECTS

## Mini-projects
- [x] D1 — My Learning Repo (pushed to my GitHub)
- [x] D2 — Contact Book CLI (`03_PROJECTS/pass1/day02_contact_book/`)
- [ ] D4 — ⭐ Attention by hand (paper → NumPy)
- [ ] D5 — ⭐ Inspect a real transformer's layers
- [ ] D7 — LLM Parameter Explorer
- [ ] D8 — Chatbot with memory
- [ ] D9 — Prompt lab, 5 styles measured
- [ ] D10 — Resume → JSON extractor + tests
- [ ] D12 — Doc loader (CLI/API, no UI yet)
- [ ] D13 — Embedding playground
- [ ] D14 — Vector search tuned & measured
- [ ] D15 — ⭐ First working RAG
- [ ] D16 — Chunking lab: 4 strategies compared
- [ ] D17 — ⭐ AskMyDocs (citations + grounding guard)
- [ ] D18 — ⭐ Golden dataset + eval harness
- [ ] D19 — Hybrid search + reranking
- [ ] D20 — Production RAG on pgvector
- [ ] D21 — 🆕 Agentic RAG extension
- [ ] D23 — Tool Box (4 tools + dispatcher)
- [ ] D24 — ⭐ Hand-built ReAct agent
- [ ] D25 — Agent with real memory
- [ ] D26 — Multi-step research agent
- [ ] D27 — 🆕 ⭐ Hand-built supervisor + subagents
- [ ] D28 — LCEL chains
- [ ] D29 — RAG rebuilt in LangChain
- [ ] D30 — First LangGraph with a cycle
- [ ] D31 — Self-correcting RAG graph
- [ ] D32 — ⭐ Supervisor + subagents, in LangGraph
- [ ] D33 — MCP server for my RAG
- [ ] D34 — Full eval suite
- [ ] D35 — RAG agent as a tested API
- [ ] D37 — Containerised stack

## Integration projects
- [x] D3 — Data Cleaning Tool (`03_PROJECTS/integration/day03_data_cleaning/`)
- [ ] D11 — Smart CLI Assistant

## 🏆 Capstones
- [ ] **D22 — CAPSTONE 1: DocBrain** (RAG by hand, zero frameworks, FastAPI/CLI — no Streamlit)
- [ ] **D38 — CAPSTONE 2: ScreenerAI-Lite** (LangGraph multi-agent, no Whisper/TTS/Streamlit yet)

## Mock interviews
- [ ] #1 Day 3 · [ ] #2 Day 6 · [ ] #3 Day 11 · [ ] #4 Day 22
- [ ] #5 Day 33 · [ ] #6 #7 #8 Day 39

**Target: ≥70% by Day 22 · ≥80% by Day 39**

---

# 🎯 THE CORE-SIX GATE — Day 39, no notes

- [ ] Draw the RAG pipeline and explain every box
- [ ] Explain **attention** and why transformers beat RNNs
- [ ] Explain what an **embedding** is and how similarity search works
- [ ] Write a **ReAct loop** from a blank file
- [ ] Explain **when to use an agent — and when not to**
- [ ] Explain what **LangChain and LangGraph** each give you, and when they're overkill
- [ ] Explain **when a subagent helps** and when it just adds cost — using BOTH the hand-built version (Day 27) and the LangGraph version (Day 32)
- [ ] Answer *"how do you know your RAG is good?"* with real metrics
- [ ] Answer *"RAG vs fine-tuning vs long context?"*
- [ ] Explain **chunk size and overlap** choices with numbers

---

# 🚩 DEFERRED — `01_TOPICS/_later/` (13 topics, two rounds)

## Round 1 — deployment-adjacent
- [ ] **AWS · Deployment · CI/CD** (15 hrs) — right after Day 39, highest value
- [ ] **System Design for AI** (11 hrs) — week 7–8, before serious interviewing
- [ ] **Observability / Langfuse** (3 hrs) — week 7
- [ ] **Security & AI Security** (6 hrs) — week 8 *(basics stay in Days 1, 9)*
- [ ] **Production AI Patterns** (4 hrs) — week 8
- [ ] **Fine-tuning / LoRA hands-on** (1 hr) — week 9+ *(concept stays in Day 20)*

## Round 2 — foundational ML/data topics, not needed for the LLM/RAG/Agents core
- [ ] **Jupyter, Pandas & NumPy** (7 hrs)
- [ ] **Machine Learning Foundations** (14 hrs)
- [ ] **Deep Learning & PyTorch** (14 hrs)
- [ ] **NLP & HuggingFace** (7 hrs)
- [ ] **Databases: SQL & MongoDB** (7 hrs) *(minimal SQL for pgvector taught directly in Day 20)*
- [ ] **Streamlit** (3 hrs) *(both capstones use FastAPI/CLI instead for now)*
- [ ] **Speech AI** (7 hrs) *(ScreenerAI's real use case — picked up as soon as capacity allows after Day 39)*

---

# RUNNING IN PARALLEL (on my own)

## DSA — needed at ~half of companies
- [ ] Arrays · [ ] Strings · [ ] Hashmaps · [ ] Two pointers
- [ ] Sliding window · [ ] Binary search · [ ] Recursion
- [ ] Trees · [ ] BFS/DFS · [ ] Basic DP
- [ ] 🆕 **Graphs (incl. DAGs)** — adjacency lists, BFS/DFS on general graphs, topological sort *(timed to land before Day 30 — LangGraph's State/Nodes/Edges/cycles depend on this intuition)*
- [ ] ~100 LeetCode easy/medium completed
