# Architecture Notes

A production AI research assistant should use a retrieval augmented generation architecture. Source connectors send documents to an ingestion service. The ingestion service chunks, embeds, and writes them to a vector database. User requests are classified, relevant chunks are retrieved, and the generation model creates a cited response.

For orchestration, a graph-based workflow is preferable to a single prompt because research tasks often need routing, retrieval, synthesis, critique, and delivery steps. LangGraph or a similar framework can make those steps explicit and easier to test.

For automation, n8n can trigger scheduled competitor scans, receive webhooks, call the research API, and deliver outputs to Slack, Notion, or email. This keeps integration logic visible to operations teams while the custom API owns retrieval and model behavior.
