QUESTION
Which architecture should we use for a weekly competitor research assistant?

INTENT
architecture_recommendation

ANSWER
Research brief for: Which architecture should we use for a weekly competitor research assistant?

Key findings:
- The research assistant should collect internal and external source material, split long documents into retrievable chunks, and answer analyst questions with citations. [research_workflow.md]
- # Architecture Notes [architecture_notes.md]
- A production AI research assistant should use a retrieval augmented generation architecture. [architecture_notes.md]

Recommendation: start with a retrieval-backed workflow, keep a human approval step for externally delivered briefs, and log every run for evaluation.

RECOMMENDED STACK
- OpenAI GPT-5.4 mini
- Pinecone Serverless
- LangGraph
- n8n
- LangSmith

ESTIMATED MONTHLY COST
$86.15

CITATIONS
- research_workflow.md score=0.336
- architecture_notes.md score=0.289
- architecture_notes.md score=0.255
- research_workflow.md score=0.236

NEXT ACTIONS
- Connect production document sources such as Notion, Drive, Slack, or Jira.
- Replace local synthesis with a provider router and structured JSON outputs.
- Add eval cases for citation accuracy, answer completeness, and cost per workflow.
