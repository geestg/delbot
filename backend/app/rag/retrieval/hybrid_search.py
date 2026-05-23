import re

from app.core.config import settings

from app.rag.retrieval.vector_search import (
    search_document
)

from app.rag.retrieval.bm25_search import (
    bm25_search
)

from app.ai.reranker.bge_reranker import (
    rerank_results
)

from app.ai.query.query_rewriter import (
    rewrite_query
)

from app.rag.query.query_expansion import (
    expand_query
)


# =========================================
# DEBUG LOGGER
# =========================================

def debug_log(message):

    if settings.DEBUG:
        print(message)


# =========================================
# CLEAN TEXT
# =========================================

def clean_text(
    text: str
):

    text = text.lower()

    text = re.sub(
        r'[^a-zA-Z0-9\s]',
        '',
        text
    )

    return text


# =========================================
# NORMALIZE RERANK SCORE
# =========================================

def normalize_rerank_score(
    score: float
):

    return 1 / (
        1 + abs(score)
    )


# =========================================
# KEYWORD BOOST
# =========================================

def keyword_boost_score(
    query: str,
    text: str
):

    score = 0

    query_words = clean_text(
        query
    ).split()

    text_lower = clean_text(
        text
    )

    for word in query_words:

        if word in text_lower:

            score += 0.05

    return score


# =========================================
# REMOVE BAD CHUNKS
# =========================================

def is_bad_chunk(
    text: str
):

    blacklist = [
        "persona",
        "ramah",
        "friendly",
        "raw:",
        "final:",
        "contoh"
    ]

    text = text.lower()

    for word in blacklist:

        if word in text:

            return True

    return False


# =========================================
# SECTION BOOST
# =========================================

def section_boost(
    result
):

    boost = 0

    section_title = result.get(
        "section_title",
        ""
    ).lower()

    text = result.get(
        "text",
        ""
    ).lower()

    # =====================================
    # VECTOR DATABASE BOOST
    # =====================================

    if (
        "vector database" in section_title
        or "vector database" in text
    ):
        boost += 0.15

    # =====================================
    # QDRANT + EMBEDDING BOOST
    # =====================================

    if (
        "qdrant" in text
        and "embedding" in text
    ):
        boost += 0.10

    return boost


# =========================================
# HYBRID SEARCH
# =========================================

def hybrid_search(
    query: str,
    document_id: str
):

    debug_log("\n" + "=" * 80)
    debug_log("HYBRID SEARCH DEBUG")
    debug_log("=" * 80)

    # =====================================
    # REWRITE QUERY
    # =====================================

    rewritten_query = rewrite_query(
        query
    )

    debug_log(
        f"\nORIGINAL QUERY: {query}"
    )

    debug_log(
        f"REWRITTEN QUERY: "
        f"{rewritten_query}"
    )

    # =====================================
    # QUERY EXPANSION
    # =====================================

    expanded_query = expand_query(
        rewritten_query
    )

    debug_log(
        f"EXPANDED QUERY: "
        f"{expanded_query}"
    )

    # =====================================
    # SEMANTIC SEARCH
    # =====================================

    semantic_results = search_document(
        query=expanded_query,
        document_id=document_id,
        limit=settings.MAX_VECTOR_RESULTS
    )

    debug_log(
        f"\nSEMANTIC RESULTS: "
        f"{len(semantic_results)}"
    )

    # =====================================
    # BM25 SEARCH
    # =====================================

    lexical_results = bm25_search(
        query=expanded_query,
        document_id=document_id,
        limit=settings.MAX_VECTOR_RESULTS
    )

    debug_log(
        f"LEXICAL RESULTS: "
        f"{len(lexical_results)}"
    )

    # =====================================
    # COMBINE RESULTS
    # =====================================

    combined = (
        semantic_results
        + lexical_results
    )

    debug_log(
        f"COMBINED RESULTS: "
        f"{len(combined)}"
    )

    # =====================================
    # REMOVE DUPLICATES
    # =====================================

    unique_results = []

    seen = set()

    for result in combined:

        key = (
            result["page"],
            result["chunk_index"]
        )

        if key not in seen:

            seen.add(key)

            unique_results.append(
                result
            )

    debug_log(
        f"UNIQUE RESULTS: "
        f"{len(unique_results)}"
    )

    # =====================================
    # FILTER BAD CHUNKS
    # =====================================

    filtered_results = []

    for result in unique_results:

        if not is_bad_chunk(
            result["text"]
        ):

            filtered_results.append(
                result
            )

    debug_log(
        f"FILTERED RESULTS: "
        f"{len(filtered_results)}"
    )

    # =====================================
    # FINAL RERANK
    # =====================================

    reranked = rerank_results(
        query=expanded_query,
        results=filtered_results
    )

    debug_log(
        f"\nRERANKED RESULTS: "
        f"{len(reranked)}"
    )

    # =====================================
    # FINAL FILTER
    # =====================================

    final_results = []

    for result in reranked:

        semantic_score = result.get(
            "score",
            0
        )

        raw_rerank_score = result.get(
            "rerank_score",
            -999
        )

        rerank_score = (
            normalize_rerank_score(
                raw_rerank_score
            )
        )

        keyword_boost = (
            keyword_boost_score(
                query=expanded_query,
                text=result["text"]
            )
        )

        metadata_boost = (
            section_boost(result)
        )

        # =================================
        # FINAL SCORE
        # =================================

        final_score = (
            semantic_score * 0.75
            + rerank_score * 0.05
            + keyword_boost
            + metadata_boost
        )

        result["normalized_rerank"] = (
            rerank_score
        )

        result["keyword_boost"] = (
            keyword_boost
        )

        result["metadata_boost"] = (
            metadata_boost
        )

        result["final_score"] = (
            final_score
        )

        # =================================
        # HARD FILTER
        # =================================

        query_words = clean_text(
            rewritten_query
        ).split()

        text_lower = clean_text(
            result["text"]
        )

        keyword_match = any(
            word in text_lower
            for word in query_words
        )

        if (
            final_score
            > settings.MIN_FINAL_SCORE
            and keyword_match
        ):

            final_results.append(
                result
            )

    # =====================================
    # SORT RESULTS
    # =====================================

    final_results = sorted(
        final_results,
        key=lambda x: x["final_score"],
        reverse=True
    )

    debug_log(
        f"FINAL RESULTS: "
        f"{len(final_results)}"
    )

    # =====================================
    # DEBUG FINAL RESULTS
    # =====================================

    if settings.DEBUG:

        for idx, result in enumerate(
            final_results[:5]
        ):

            print("\n" + "=" * 50)

            print(
                f"TOP RESULT {idx+1}"
            )

            print(
                f"PAGE: "
                f"{result['page']}"
            )

            print(
                f"CHUNK: "
                f"{result['chunk_index']}"
            )

            print(
                f"SEMANTIC SCORE: "
                f"{result['score']}"
            )

            print(
                f"RAW RERANK: "
                f"{result['rerank_score']}"
            )

            print(
                f"NORMALIZED RERANK: "
                f"{result['normalized_rerank']}"
            )

            print(
                f"KEYWORD BOOST: "
                f"{result['keyword_boost']}"
            )

            print(
                f"METADATA BOOST: "
                f"{result['metadata_boost']}"
            )

            print(
                f"FINAL SCORE: "
                f"{result['final_score']}"
            )

            if result.get("neighbor"):

                print(
                    "NEIGHBOR CHUNK: TRUE"
                )

            print("\nTEXT:\n")

            print(
                result["text"][:300]
            )

    debug_log("\n" + "=" * 80)
    debug_log("HYBRID SEARCH END")
    debug_log("=" * 80)

    # =====================================
    # RETURN
    # =====================================

    return final_results[:5]