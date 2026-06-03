# Demo Walkthrough

## 1. Start the CLI Demo

```bash
python3 run_demo.py
```

## 2. What Happens

The assistant loads the sample research corpus, chunks each document, classifies the question, retrieves the most relevant source snippets, generates a cited brief, recommends a production stack, and estimates monthly infrastructure cost.

## 3. Example Question

```text
Which architecture should we use for a weekly competitor research assistant?
```

## 4. Expected Result

- Intent: `architecture_recommendation`
- Recommended stack: OpenAI GPT-5.4 mini, Pinecone Serverless, LangGraph, n8n, LangSmith
- Estimated monthly cost: `$86.15`
- Citations: retrieved from `research_workflow.md` and `architecture_notes.md`

## 5. API Demo

```bash
uvicorn app.api:app --reload
curl -X POST http://127.0.0.1:8000/research \
  -H "Content-Type: application/json" \
  -d '{"question":"Which architecture should we use for a weekly competitor research assistant?"}'
```

## 6. Verification

```bash
python3 -m unittest discover -s tests
```

Expected result:

```text
Ran 4 tests
OK
```
