from app.rag.pipelines.rag_pipeline import run_document_rag

DOCUMENT_ID = "f03d82b7-7c1a-45c3-879f-d12413abcb74"

SESSION_ID = "session_1"


result = run_document_rag(
    query="Apa fungsi Qdrant?",
    document_id=DOCUMENT_ID,
    session_id=SESSION_ID
)

print("\nANSWER:\n")

print(result["answer"])

print("\nCITATIONS:\n")

for citation in result["citations"]:
    print(citation)