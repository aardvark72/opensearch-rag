from backend.app.rag.chunking import chunk_text

sample = """OpenSearch is used for retrieval.
PostgreSQL stores metadata.
Kafka handles updates.
Valkey caches hot queries."""

if __name__ == "__main__":
    print(chunk_text(sample))
