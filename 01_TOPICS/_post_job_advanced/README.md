# Post-Job Advanced Topics — learn these AFTER landing the job

These are genuinely **senior/staff-level or infrastructure-specialist** topics. They are not part of "intermediate GenAI Engineer, interview-ready" — the goal this entire 39-day plan targets. They matter for a *later* career stage: once you're working, you pick these up on the job, driven by what your actual team/company uses, rather than guessing which cloud or which observability platform to learn in advance.

**Why this is a separate folder from `01_TOPICS/_later/`:** `_later/` holds topics deferred only a few weeks (your second 6 weeks, still pre-job, still part of getting fully interview-ready for a broader ML-generalist profile). This folder holds topics that are reasonably deferred until **after** you have a job — they are typically taught on the job, differ company to company (which cloud, which observability tool, which agent framework), or are simply too deep/specialized for an intermediate role to be expected to know already.

No 8-file folders are built out for these yet — that would mean building 20+ speculative topic folders for tools you don't know you'll even use. When one of these becomes relevant (a job uses AWS Bedrock specifically, or you need Kubernetes for a specific project), build out that one topic's full 8 files then, with real hands-on practice tied to a real need — not before.

## Cloud platforms (pick based on your actual job, not all three)
| Topic | Why it waits |
|---|---|
| **AWS**: Bedrock, SageMaker, ECS/EKS, Lambda, CloudWatch | Companies pick one cloud; learning all three now is guessing. `_later/aws_deployment_cicd` already covers general AWS deployment — these are AWS's AI-specific services on top of that |
| **GCP**: Vertex AI, Gemini, Cloud Run, GKE, BigQuery | Same reasoning — learn if your job uses GCP |
| **Azure**: Azure AI, Azure OpenAI, AKS, Functions, Azure Monitor | Same reasoning — ScreenerAI already uses Azure Blob, but the full Azure AI stack is a job-specific deep dive, not a general requirement |
| **Kubernetes** | Explicitly out of scope per `CLAUDE.md` — this is SRE/platform-engineer territory, not an AI Engineer's day-to-day skill at intermediate level |

## AgentOps / GenAI Ops (production infrastructure, not app-building)
- CI/CD pipelines for ML (GitHub Actions beyond basics, model versioning, prompt versioning as a formal system, dataset versioning, experiment tracking)
- Canary deployment, rollbacks, auto-scaling for AI services
- Full eval pipelines as a CI gate (regression testing, online evals, human evaluation at scale)

## Full observability stack
- **OpenTelemetry**: traces, spans, metrics, semantic conventions
- **Platforms**: LangSmith, Langfuse, Arize Phoenix, cloud-native observability
- Full distributed tracing: agent trace, LLM calls, tool calls, retrieval steps, handoffs, as one coherent trace tree
- `_later/observability_cost` already covers the *concept* of why observability matters and basic cost tracking — this is the deep, tool-specific version

## AI security — deep/specialist layer
`_later/security` already covers the general topic. These are the deeper, red-team-adjacent pieces:
- Indirect prompt injection (via retrieved documents/tool outputs, not just direct user input)
- Jailbreaking techniques and defenses
- PII detection pipelines, data leakage prevention
- Agent sandboxing (isolating what an agent's code execution tool can actually touch)
- AI red teaming as a practice/discipline

## Alternative/enterprise agent frameworks
Your plan teaches LangGraph in depth, built on hand-built agents first. These are other frameworks that solve the same problem — learn one if a specific job requires it, not speculatively:
- Google ADK (Agent Development Kit)
- OpenAI Agents SDK
- Pydantic AI

## Advanced/niche RAG variants
Your plan already covers hybrid search, reranking, query rewriting, agentic RAG, and (just added) Corrective RAG and Self-RAG. These remaining variants are genuinely niche — asked rarely, and each is really a specialized add-on once standard RAG is solid:
- **Parent-child retrieval** (retrieve small chunks, return their larger parent chunk for full context)
- **GraphRAG** (also tracked in `_later/llamaindex`-adjacent territory — retrieval over a knowledge graph instead of flat vectors)
- **Multimodal RAG** (retrieving across images/tables/text together, not just text)

## AI System Design — the deep version
`_later/system_design` already covers the interview-answerable version (architecture, model selection, RAG vs fine-tuning, agent vs workflow). This is the staff-engineer version, learned by actually operating systems at scale:
- Event-driven architecture, message queues
- Fault tolerance and reliability engineering for AI services at scale
- Latency optimization and cost engineering as an ongoing discipline, not a one-time decision

---

**The honest line:** none of this blocks you from getting hired as an intermediate GenAI Engineer. Interviewers for that level test whether you can build and reason about RAG/Agents/LangChain/LangGraph well — not whether you've operated Kubernetes or instrumented OpenTelemetry. This list is genuinely valuable for *growing into* a senior/staff role, and it's exactly the kind of thing a job teaches you faster than self-study can, because you'll learn the specific tools your actual team already uses.
