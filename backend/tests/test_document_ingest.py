from app.rag.ingestion.ingest_document import ingest_document

result = ingest_document(
    "storage/documents/delbot.pdf"
)

print(result)