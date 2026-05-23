from rank_bm25 import BM25Okapi

from app.database.qdrant import qdrant_client
from app.rag.retrieval.filters import document_filter

COLLECTION_NAME = "documents"


def bm25_search(
    query: str,
    document_id: str,
    limit: int = 10
):

    # ============================================
    # FETCH DOCUMENT CHUNKS
    # ============================================

    scroll_result = qdrant_client.scroll(
        collection_name=COLLECTION_NAME,
        scroll_filter=document_filter(document_id),
        limit=100
    )

    points = scroll_result[0]

    # ============================================
    # EMPTY RESULT GUARD
    # ============================================

    if not points:

        print("\nBM25: No points found")
        print(f"DOCUMENT ID: {document_id}")

        return []

    documents = []
    payloads = []

    # ============================================
    # BUILD CORPUS
    # ============================================

    for point in points:

        payload = point.payload

        text = payload.get("text", "").strip()

        # skip empty text
        if not text:
            continue

        documents.append(
            text.split()
        )

        payloads.append(payload)

    # ============================================
    # EMPTY DOCUMENT GUARD
    # ============================================

    if not documents:

        print("\nBM25: No valid documents")
        print(f"DOCUMENT ID: {document_id}")

        return []

    # ============================================
    # BM25 INIT
    # ============================================

    bm25 = BM25Okapi(documents)

    tokenized_query = query.split()

    scores = bm25.get_scores(
        tokenized_query
    )

    ranked = sorted(
        zip(scores, payloads),
        key=lambda x: x[0],
        reverse=True
    )

    # ============================================
    # FORMAT RESULTS
    # ============================================

    results = []

    for score, payload in ranked[:limit]:

        results.append({
            "score": float(score),
            "text": payload.get("text", ""),
            "document_id": payload.get("document_id"),
            "document_name": payload.get("document_name"),
            "page": payload.get("page"),
            "chunk_index": payload.get("chunk_index")
        })

    return results