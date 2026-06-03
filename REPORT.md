# Recommendation Report: AI Research Assistant

## 1. Selected Business Use Case

The selected use case is an **AI Research Assistant** for business teams. The assistant automates recurring research workflows such as competitor monitoring, vendor comparison, product discovery, and internal knowledge synthesis. It retrieves relevant source material, produces cited briefs, routes complex tasks to stronger models, and delivers outputs to collaboration tools after optional human review.

## 2. Tool and Platform Evaluation

Research date: 2026-06-03.

| Tool / platform | Capabilities | Pricing snapshot | Scalability | Ease of integration | Limitations | Best use cases |
|---|---|---:|---|---|---|---|
| OpenAI API | Strong general generation, structured outputs, tool use, multimodal options, caching, batch processing, web search tool | GPT-5.4 mini: $0.75 / 1M input tokens and $4.50 / 1M output tokens; Batch API saves 50% | High; enterprise tiers, data residency, batch, flex and priority processing | Excellent SDK/API ecosystem | Closed model; token costs rise with long context; provider dependency | Default synthesis, structured JSON outputs, business writing, agent workflows |
| Claude Sonnet 4.6 | Long-context reasoning, agentic tasks, coding, professional writing, computer-use workflows | Starts at $3 / 1M input tokens and $15 / 1M output tokens; prompt caching and batch discounts available | High; available on Claude Platform, Bedrock, Vertex AI, Microsoft Foundry | Good APIs; strong for fallback reasoning | More expensive than mini models; model-family availability can shift | Complex synthesis, long-context review, careful research critique |
| Gemini API | Fast models, long context, multimodal support, Google Search/Maps grounding, batch and flex options | Gemini 3.1 Flash-Lite standard: $0.25 / 1M input tokens and $1.50 / 1M output tokens; Gemini 3.1 Pro Preview starts at $2 / $12 for <=200k-token prompts | High; paid, enterprise, provisioned throughput | Strong if already using Google Cloud/AI Studio | Pricing and model names change often; grounding calls can add cost | High-volume classification, extraction, low-cost routing, Google ecosystem |
| LangChain / LangGraph / LangSmith | Agent/workflow orchestration, retrieval chains, graph state, tracing, evals, prompt iteration | LangSmith Developer: $0 seat with 5k base traces/month; Plus: $39/seat/month plus usage | Strong for agent observability and repeatable workflow graphs | Good Python ecosystem; supports many model providers | Framework complexity; easy to overbuild if workflow is simple | Stateful agent workflows, eval-driven development, observability |
| n8n | Workflow automation, app integrations, scheduled jobs, webhooks, AI agent/RAG templates | Cloud Starter: 20 EUR/month annually for 2.5k workflow executions; Pro: 50 EUR/month annually for 10k | Good for business workflows; self-host and enterprise options | Very easy for Slack, Notion, email, CRM, webhooks | Complex AI logic is better kept in code; cloud pricing by workflow executions | Scheduled competitor scans, delivery workflows, human approval routing |
| Pinecone | Managed vector database, dense/sparse/full-text indexes, serverless retrieval, production plans | Starter free; Builder $20/month; Standard $50/month minimum; Enterprise $500/month minimum | High; managed infrastructure, multi-cloud production tiers | Easy APIs and SDKs | Separate embedding/model costs; vendor lock-in | Production RAG retrieval, semantic search, large knowledge bases |

Sources: OpenAI pricing page, Anthropic Claude Sonnet page, Anthropic pricing docs, Google Gemini pricing page, LangChain pricing page, n8n pricing page, and Pinecone pricing page.

## 3. Prototype / POC

The included prototype is a local RAG-style research assistant. It:

1. Loads Markdown documents from `data/sample_corpus`.
2. Splits them into chunks.
3. Uses token-based cosine similarity to retrieve relevant source snippets.
4. Classifies the request intent.
5. Generates a deterministic grounded brief with citations.
6. Recommends a stack and estimates monthly cost.

The POC avoids mandatory API keys so evaluators can run it immediately. The same workflow can be upgraded by replacing `LocalSynthesisModel` with an OpenAI/Claude/Gemini provider and replacing local retrieval with Pinecone.

## 4. Recommended Architecture

```mermaid
flowchart LR
  A[Scheduled trigger or analyst question] --> B[Ingest source documents]
  B --> C[Chunk and embed content]
  C --> D[Vector database retrieval]
  A --> E[Classify request intent]
  E --> F[Route to model]
  D --> F
  F --> G[Generate cited research brief]
  G --> H[Human review for high-impact outputs]
  H --> I[Deliver to Slack, Notion, email, or dashboard]
  G --> J[Trace, evaluate, and monitor cost]
```

Recommended production stack:

- API service: FastAPI
- Orchestration: LangGraph for explicit workflow states
- Default model: OpenAI GPT-5.4 mini for synthesis and structured outputs
- Fallback model: Claude Sonnet 4.6 for complex long-context analysis
- Low-cost router: Gemini 3.1 Flash-Lite for classification/extraction
- Retrieval: Pinecone managed vector database
- Automation: n8n for schedules, business integrations, and review workflows
- Observability: LangSmith for traces, evaluations, and feedback datasets

## 5. Why These Tools

OpenAI GPT-5.4 mini is the recommended default because it has a strong cost/performance fit for business research summaries and structured response generation. Claude Sonnet 4.6 is recommended as a fallback for complex reasoning and long-running agentic tasks. Gemini Flash-Lite is useful for routing and extraction where throughput and price matter. Pinecone is appropriate when the research corpus outgrows local retrieval and needs managed vector search. n8n keeps non-engineering workflow logic visible, while LangSmith gives engineering teams the tracing and evaluations needed to improve reliability over time.

## 6. Estimated Infrastructure Cost

Assumption: 3,000 research questions per month, average 1,800 input tokens and 600 output tokens per completed workflow, one small production knowledge base, and n8n cloud automation.

| Component | Estimate |
|---|---:|
| OpenAI GPT-5.4 mini generation | ~$12.15/month |
| Pinecone Builder plan | $20/month |
| n8n Pro plan | ~50 EUR/month |
| LangSmith Developer | $0/month until free trace allowance is exceeded |
| Hosting for FastAPI service | ~$10-25/month on a small container/VPS |
| Total early production estimate | ~$90-110/month plus taxes and overages |

Cost optimization options:

- Use batch processing for non-urgent scheduled briefs.
- Cache repeated retrieval and synthesis results.
- Route classification/extraction to Gemini Flash-Lite.
- Use smaller context windows with reranking before synthesis.
- Track cost per workflow in LangSmith or application logs.

## 7. Risks and Limitations

- Hallucination: require citations, quote source snippets, and score citation faithfulness.
- Stale data: schedule ingestion and display source timestamps.
- Prompt injection: separate trusted and untrusted corpora; sanitize retrieved documents.
- Data privacy: avoid sending sensitive documents to providers without contractual review.
- Cost overrun: enforce token budgets, request caps, and alerts.
- Evaluation gaps: build a test set for answer correctness, citation grounding, and latency.
- Workflow brittleness: keep graph steps small, observable, and retryable.

## 8. Scaling Plan

Start with the included FastAPI service and local retrieval. Move ingestion to asynchronous jobs when source volume grows. Add Pinecone for managed retrieval and LangGraph for multi-step orchestration. Use n8n for scheduled triggers and business app delivery. Add model routing so cheap models handle simple extraction while stronger models handle final synthesis and critique. For enterprise scale, add SSO, RBAC, private networking, audit logs, provider failover, cached embeddings, and continuous evaluations.

## 9. Demo Walkthrough

Run:

```bash
python3 run_demo.py
```

Expected behavior:

- The assistant classifies the question as an architecture recommendation.
- It retrieves the most relevant architecture and workflow notes.
- It produces a cited research brief.
- It recommends a production stack and estimates monthly cost.

## 10. Source Links

- [OpenAI API pricing](https://openai.com/api/pricing/)
- [Claude Sonnet 4.6](https://www.anthropic.com/claude/sonnet)
- [Claude pricing docs](https://platform.claude.com/docs/en/about-claude/pricing)
- [Gemini Developer API pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [LangChain / LangSmith pricing](https://www.langchain.com/pricing)
- [n8n pricing](https://n8n.io/pricing/)
- [Pinecone pricing](https://www.pinecone.io/pricing/)
