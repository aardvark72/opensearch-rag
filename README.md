# OpenSearch + RAG Capstone Starter

A GitHub-ready starter repository for a **Real-Time Enterprise Support Copilot** using:

- OCI Search with OpenSearch
- OCI Streaming (Kafka-compatible)
- OCI Database with PostgreSQL
- OCI Cache with Valkey
- RAG for grounded answers with citations

## What this repo gives you

- Backend FastAPI scaffold
- PostgreSQL models
- OpenSearch client + mapping stubs
- Chunking / embeddings / RAG modules
- Kafka producer / consumer stubs
- Valkey cache helper
- Minimal frontend starter page
- Sample `.env.example`

## Suggested local run order

1. Copy `.env.example` to `.env`
2. Install backend dependencies
3. Run PostgreSQL / Valkey / Kafka locally if needed
4. Start backend
5. Connect to OCI services
6. Replace stubs with your OCI credentials and endpoints

## Project layout

```text
backend/
  app/
    api/
    cache/
    core/
    db/
    queue/
    rag/
    search/
frontend/
workers/
scripts/
```

## Next step

Start with `backend/app/main.py`, then implement:
1. document ingestion
2. OpenSearch indexing
3. hybrid retrieval
4. RAG answer generation
5. UI integration
