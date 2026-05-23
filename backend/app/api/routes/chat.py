from fastapi import APIRouter

from app.rag.pipelines.rag_pipeline import run_document_rag

router = APIRouter()

@router.post("/chat/document")
def document_chat(payload: dict):

    query = payload["query"]
    document_id = payload["document_id"]

    result = run_document_rag(
        query=query,
        document_id=document_id
    )

    return result