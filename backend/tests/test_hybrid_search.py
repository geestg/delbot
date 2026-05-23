from app.rag.retrieval.hybrid_search import hybrid_search

DOCUMENT_ID = "14365d15-e5e5-4fdc-a9e2-b0411d2a8703"

results = hybrid_search(
    query="Qdrant embedding vector database",
    document_id=DOCUMENT_ID
)

for r in results:

    print("=" * 50)

    print("PAGE:", r["page"])

    print("RERANK:", r["rerank_score"])

    print(r["text"][:400])