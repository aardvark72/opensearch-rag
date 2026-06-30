# Architecture

- PostgreSQL: source of truth
- Kafka / OCI Streaming: document change events
- OpenSearch: retrieval layer
- Valkey: cache
- LLM: answer generation
