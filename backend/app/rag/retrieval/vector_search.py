from app.database.qdrant import (
    qdrant_client
)

from app.rag.retrieval.filters import (
    document_filter
)

from app.cache.embedding_cache import (
    cached_embedding
)

from app.core.config import (
    settings
)


COLLECTION_NAME = "documents"


# =========================================
# CLEAN TEXT
# =========================================

def clean_text(
    text: str
):

    return text.lower()


# =========================================
# SEMANTIC SIMILARITY
# =========================================

def semantic_similarity(
    query_embedding,
    text_embedding
):

    similarity = (
        query_embedding @ text_embedding
    )

    return float(similarity)


# =========================================
# GET NEIGHBOR CHUNKS
# =========================================

def get_neighbor_chunks(
    document_id: str,
    chunk_index: int
):

    neighbors = []

    target_indexes = [
        chunk_index - 1,
        chunk_index + 1
    ]

    for idx in target_indexes:

        if idx < 0:
            continue

        results = qdrant_client.scroll(
            collection_name=COLLECTION_NAME,
            scroll_filter={
                "must": [
                    {
                        "key": "document_id",
                        "match": {
                            "value": document_id
                        }
                    },
                    {
                        "key": "chunk_index",
                        "match": {
                            "value": idx
                        }
                    }
                ]
            },
            limit=1,
            with_payload=True,
            with_vectors=False
        )

        points = results[0]

        if len(points) > 0:

            point = points[0]

            neighbors.append({
                "score": 0.0,
                "text": point.payload["text"],
                "document_id": point.payload["document_id"],
                "document_name": point.payload["document_name"],
                "page": point.payload["page"],
                "chunk_index": point.payload["chunk_index"],
                "neighbor": True
            })

    # =====================================
    # SORT NEIGHBORS
    # =====================================

    neighbors = sorted(
        neighbors,
        key=lambda x: x["chunk_index"]
    )

    return neighbors


# =========================================
# MERGE CONTEXT
# =========================================

def merge_chunk_with_neighbors(
    main_chunk,
    neighbors
):

    merged_texts = []

    # =====================================
    # ADD PREVIOUS CHUNK
    # =====================================

    for neighbor in neighbors:

        if (
            neighbor["chunk_index"]
            < main_chunk["chunk_index"]
        ):

            merged_texts.append(
                neighbor["text"]
            )

    # =====================================
    # ADD MAIN CHUNK
    # =====================================

    merged_texts.append(
        main_chunk["text"]
    )

    # =====================================
    # ADD NEXT CHUNK
    # =====================================

    for neighbor in neighbors:

        if (
            neighbor["chunk_index"]
            > main_chunk["chunk_index"]
        ):

            merged_texts.append(
                neighbor["text"]
            )

    merged_text = "\n\n".join(
        merged_texts
    )

    merged_result = {
        **main_chunk,
        "text": merged_text
    }

    return merged_result


# =========================================
# VECTOR SEARCH
# =========================================

def search_document(
    query: str,
    document_id: str,
    limit: int = None
):

    if limit is None:

        limit = settings.MAX_VECTOR_RESULTS

    # =====================================
    # EMBEDDING QUERY
    # =====================================

    query_embedding = cached_embedding(
        query
    )

    query_vector = (
        query_embedding.tolist()
    )

    # =====================================
    # VECTOR SEARCH
    # =====================================

    results = qdrant_client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        query_filter=document_filter(
            document_id
        ),
        limit=limit
    )

    # =====================================
    # PARSE RESULTS
    # =====================================

    parsed_results = []

    for result in results.points:

        parsed_results.append({
            "score": result.score,
            "text": result.payload["text"],
            "document_id": result.payload["document_id"],
            "document_name": result.payload["document_name"],
            "page": result.payload["page"],
            "chunk_index": result.payload["chunk_index"],
            "neighbor": False
        })

    # =====================================
    # MERGE NEIGHBOR CONTEXT
    # =====================================

    expanded_results = []

    for result in parsed_results:

        neighbors = get_neighbor_chunks(
            document_id=result["document_id"],
            chunk_index=result["chunk_index"]
        )

        # =================================
        # SEMANTIC NEIGHBOR FILTER
        # =================================

        relevant_neighbors = []

        for neighbor in neighbors:

            neighbor_embedding = (
                cached_embedding(
                    neighbor["text"]
                )
            )

            similarity = semantic_similarity(
                query_embedding=query_embedding,
                text_embedding=neighbor_embedding
            )

            print(
                f"\nNEIGHBOR SIMILARITY "
                f"(Chunk {neighbor['chunk_index']}): "
                f"{similarity}"
            )

            if (
                similarity
                > settings.MIN_NEIGHBOR_SIMILARITY
            ):

                relevant_neighbors.append(
                    neighbor
                )

        # =================================
        # MERGE ONLY RELEVANT NEIGHBORS
        # =================================

        merged_result = merge_chunk_with_neighbors(
            main_chunk=result,
            neighbors=relevant_neighbors
        )

        expanded_results.append(
            merged_result
        )

    # =====================================
    # REMOVE DUPLICATES
    # =====================================

    unique_results = []

    seen = set()

    for result in expanded_results:

        key = (
            result["page"],
            result["chunk_index"]
        )

        if key not in seen:

            seen.add(key)

            unique_results.append(
                result
            )

    # =====================================
    # DEBUG
    # =====================================

    print("\n" + "=" * 80)
    print("VECTOR SEARCH RESULTS")
    print("=" * 80)

    for idx, result in enumerate(
        unique_results[:5]
    ):

        print("\n" + "-" * 50)

        print(
            f"RESULT {idx+1}"
        )

        print(
            f"PAGE: {result['page']}"
        )

        print(
            f"CHUNK: {result['chunk_index']}"
        )

        print(
            f"SCORE: {result.get('score')}"
        )

        if result.get("neighbor"):

            print(
                "NEIGHBOR CHUNK: TRUE"
            )

        print("\nTEXT:\n")

        print(
            result["text"][:1000]
        )

    # =====================================
    # RETURN
    # =====================================

    return unique_results[
        :settings.MAX_VECTOR_RESULTS
    ]