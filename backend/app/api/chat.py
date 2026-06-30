from fastapi import APIRouter

router = APIRouter()

@router.post("/")
def chat(payload: dict):
    # TODO: retrieve from OpenSearch, build prompt, call LLM, cache result
    return {
        "question": payload.get("question", ""),
        "answer": "Stub answer",
        "citations": []
    }
