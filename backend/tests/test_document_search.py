from app.rag.retrieval.vector_search import search_document

DOCUMENT_ID = "b3dd570a-350d-4608-a43d-6597c735b6e2"

results = search_document(
    query="Apa isi dokumen ini?",
    document_id=DOCUMENT_ID
)

for r in results:

    print("=" * 50)

    print("SCORE:", r["score"])
    print("DOCUMENT:", r["document_name"])
    print("PAGE:", r["page"])

    print("\nTEXT:\n")

    print(r["text"][:500])