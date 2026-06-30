from fastapi import APIRouter, Query

router = APIRouter()

@router.get("/")
def search(q: str = Query(...), k: int = 5):
    # TODO: call OpenSearch hybrid retrieval
    return {
        "query": q,
        "k": k,
        "results": []
    }
