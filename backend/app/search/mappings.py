INDEX_NAME = "knowledge_chunks"

CHUNK_INDEX_MAPPING = {
    "settings": {
        "index": {
            "knn": True
        }
    },
    "mappings": {
        "properties": {
            "document_id": {"type": "integer"},
            "chunk_index": {"type": "integer"},
            "title": {"type": "text"},
            "source": {"type": "keyword"},
            "tags": {"type": "keyword"},
            "chunk_text": {"type": "text"},
            "version": {"type": "keyword"},
            "created_at": {"type": "date"},
            "embedding": {
                "type": "knn_vector",
                "dimension": 384
            }
        }
    }
}
