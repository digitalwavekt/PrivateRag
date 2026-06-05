# Architecture

The system separates app data, retrieval, model serving, and jobs:

- Frontend: Next.js 15 internal dashboard.
- Backend: FastAPI API and agent orchestration.
- Data: PostgreSQL tables for users, workspaces, documents, chunks, sources, repos, API keys, audit logs, decisions, agent runs, and tool calls.
- Vectors: Qdrant collections `workspace_documents`, `live_sources`, `codebase_chunks`, and `project_memory`.
- Jobs: Redis plus ARQ workers for source refresh and ingestion jobs.
- Storage: MinIO locally or S3 in AWS.
- LLM: vLLM OpenAI-compatible endpoint, with Ollama reserved for local testing.

Retrieval flow: classify intent, fetch dense context from Qdrant, apply workspace/source filters, score trust and freshness, pass untrusted evidence to the model, return citations and confidence.

