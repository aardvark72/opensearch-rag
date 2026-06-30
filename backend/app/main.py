from fastapi import FastAPI
from backend.app.api import search, ingest, chat, health

app = FastAPI(title="OpenSearch RAG Copilot")

app.include_router(health.router)
app.include_router(search.router, prefix="/search", tags=["search"])
app.include_router(ingest.router, prefix="/ingest", tags=["ingest"])
app.include_router(chat.router, prefix="/chat", tags=["chat"])

@app.get("/")
def root():
    return {
        "service": "OpenSearch RAG Copilot",
        "status": "ok"
    }
