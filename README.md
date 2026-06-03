# AI Research Assistant Workflow Automation

Selected use case: **AI Research Assistant**

This repository contains a working proof of concept for an AI-powered research workflow that helps a business analyst collect internal notes, retrieve relevant context, generate a grounded brief, compare solution options, and estimate costs.

## What the POC demonstrates

- Local RAG-style retrieval over a small document corpus
- Query classification for research workflow routing
- Grounded answer generation with source snippets
- Tool/model recommendation logic
- Simple infrastructure cost estimation
- Optional FastAPI endpoint for integration into automations

The core prototype uses only the Python standard library so it can run without API keys. In production, the `LocalSynthesisModel` seam would be replaced by OpenAI, Claude, Gemini, or a multi-model router.

## Quick Start

```bash
python3 run_demo.py
```

Run tests:

```bash
python3 -m unittest discover -s tests
```

Optional API server:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.api:app --reload
```

Then POST:

```bash
curl -X POST http://127.0.0.1:8000/research \
  -H "Content-Type: application/json" \
  -d '{"question":"Which architecture should we use for a weekly competitor research assistant?"}'
```

## Repository Structure

```text
app/
  api.py                    # Optional FastAPI wrapper
  research_assistant.py     # Core RAG and recommendation workflow
data/sample_corpus/         # Example business research documents
docs/
  demo_output.md            # Captured walkthrough output
  workflow_diagram.mmd      # Mermaid workflow diagram
tests/                      # Unit tests
REPORT.md                   # Research comparison and recommendation report
run_demo.py                 # CLI walkthrough
```

## Production Direction

Recommended production stack:

- Orchestration: LangGraph/LangChain for stateful research workflow steps
- LLMs: OpenAI GPT-5.4 mini for default synthesis, Claude Sonnet for complex reasoning fallback, Gemini Flash-Lite for high-volume low-cost classification
- Retrieval: Pinecone serverless in production, local/vector-lite store for prototyping
- Workflow automation: n8n for scheduled triggers, Slack/Email/Notion delivery, and human review routing
- Observability: LangSmith traces and evaluation datasets

See [REPORT.md](REPORT.md) for the full comparison, cost estimate, risks, and scaling plan.
