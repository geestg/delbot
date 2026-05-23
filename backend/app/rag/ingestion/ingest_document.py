import uuid

from app.rag.ingestion.pdf_loader import load_pdf_pages
from app.rag.ingestion.chunking import chunk_document
from app.rag.ingestion.embedding_pipeline import ingest_chunks

def ingest_document(file_path: str):

    document_id = str(uuid.uuid4())

    document_name = file_path.split("/")[-1]

    pages = load_pdf_pages(file_path)

    chunks = chunk_document(
        pages=pages,
        document_id=document_id,
        document_name=document_name
    )

    ingest_chunks(chunks)

    return {
        "document_id": document_id,
        "document_name": document_name,
        "chunks": len(chunks)
    }