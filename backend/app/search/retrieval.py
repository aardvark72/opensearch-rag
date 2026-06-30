from typing import List, Dict, Any

def build_hybrid_query(question_embedding: list[float], query_text: str, k: int = 5) -> dict:
    return {
        "size": k,
        "query": {
            "bool": {
                "should": [
                    {"match": {"chunk_text": {"query": query_text, "boost": 2.0}}},
                    {
                        "knn": {
                            "embedding": {
                                "vector": question_embedding,
                                "k": k
                            }
                        }
                    }
                ]
            }
        }
    }

def format_retrieval_results(results: List[Dict[str, Any]]) -> str:
    lines = []
    for item in results:
        lines.append(f"[chunk {item.get('chunk_id')}] {item.get('chunk_text')}")
    return "

".join(lines)
