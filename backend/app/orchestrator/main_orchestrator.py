from app.orchestrator.query_router import (
    classify_query
)

from app.rag.pipelines.rag_pipeline import (
    run_document_rag
)


# =========================================================
# MAIN ORCHESTRATOR
# =========================================================

def process_query(

    query: str,

    document_id: str,

    session_id: str
):

    # =====================================================
    # CLASSIFY QUERY
    # =====================================================

    route = classify_query(query)

    print("\n" + "=" * 80)
    print("ORCHESTRATOR")
    print("=" * 80)

    print("QUERY:", query)

    print("ROUTE:", route)

    # =====================================================
    # FAQ
    # =====================================================

    if route == "FAQ":

        return {
            "route": route,
            "answer": "FAQ pipeline belum dibuat."
        }

    # =====================================================
    # TITLE GENERATION
    # =====================================================

    elif route == "TITLE_GENERATION":

        return {
            "route": route,
            "answer": "Title generation pipeline belum dibuat."
        }

    # =====================================================
    # ANALYTICS
    # =====================================================

    elif route == "ANALYTICS":

        return {
            "route": route,
            "answer": "Analytics pipeline belum dibuat."
        }

    # =====================================================
    # DOCUMENT RAG
    # =====================================================

    elif route == "DOCUMENT_RAG":

        result = run_document_rag(
            query=query,
            document_id=document_id,
            session_id=session_id
        )

        result["route"] = route

        return result

    # =====================================================
    # GENERAL RAG
    # =====================================================

    else:

        result = run_document_rag(
            query=query,
            document_id=document_id,
            session_id=session_id
        )

        result["route"] = route

        return result