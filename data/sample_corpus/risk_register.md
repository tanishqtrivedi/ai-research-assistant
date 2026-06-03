# Risk Register

The largest risks are hallucinated claims, stale source material, prompt injection from untrusted documents, data leakage to model providers, and runaway API cost. The assistant should cite retrieved sources, separate trusted and untrusted corpora, redact sensitive content, and enforce budget limits.

Production deployments should include human review for high-impact decisions, automated evaluations for citation faithfulness, and observability for token usage and latency. Access controls should limit who can query sensitive research spaces.

Scaling requires asynchronous ingestion, caching, batch processing for non-urgent jobs, queue-based workflow execution, and rate limit handling across model providers.
