from fastapi import APIRouter

router = APIRouter()

@router.post("/document")
def ingest_document(payload: dict):
    # TODO: write to Postgres, emit Kafka event, index chunks
    return {"status": "queued", "payload": payload}
