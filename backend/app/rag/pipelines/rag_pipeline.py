from app.core.config import settings

from app.rag.retrieval.hybrid_search import hybrid_search
from app.rag.retrieval.context_builder import build_context

from app.ai.llm.ollama_client import generate

from app.memory.conversation_memory import (
    save_message,
    load_memory
)

from app.memory.memory_formatter import (
    build_memory_context
)

from app.monitoring.retrieval_logger import (
    log_retrieval
)

from app.monitoring.prompt_logger import (
    log_prompt
)

from app.monitoring.response_logger import (
    log_response
)

from app.monitoring.latency_tracker import (
    LatencyTracker
)

from app.monitoring.hallucination_detector import (
    detect_hallucination
)


# =========================================================
# SYSTEM PROMPT
# =========================================================

SYSTEM_PROMPT = """
Anda adalah DELBot,
AI Academic Assistant.

ATURAN:

- Jawab berdasarkan DOCUMENT CONTEXT.
- Jangan menggunakan pengetahuan eksternal.
- Jangan membuat informasi baru.
- Boleh menyimpulkan secara langsung
  jika kesimpulan jelas berasal dari context.
- Jangan membuat asumsi liar.
- Jawaban harus singkat, faktual, dan relevan.

Jika informasi benar-benar tidak tersedia:
"Informasi tidak ditemukan pada dokumen."

CONTOH:

Context:
"Qdrant digunakan untuk vector search"

Jawaban:
"Qdrant berfungsi untuk vector search."

Context:
"Redis digunakan untuk cache"

Jawaban:
"Redis digunakan untuk cache."

YANG DILARANG:
- menjelaskan teknologi detail
- improvisasi di luar context
- pengetahuan umum eksternal
"""


# =========================================================
# MAIN RAG PIPELINE
# =========================================================

def run_document_rag(
    query: str,
    document_id: str,
    session_id: str
):

    # =====================================================
    # START LATENCY TRACKER
    # =====================================================

    tracker = LatencyTracker()

    tracker.start()

    # =====================================================
    # LOAD MEMORY
    # =====================================================

    memory = load_memory(
        session_id
    )

    # =====================================================
    # HYBRID SEARCH
    # =====================================================

    retrieval_results = hybrid_search(
        query=query,
        document_id=document_id
    )

    # =====================================================
    # FILTER LOW QUALITY RESULTS
    # =====================================================

    filtered_results = []

    for r in retrieval_results:

        final_score = r.get(
            "final_score",
            0
        )

        if (
            final_score
            >= settings.MIN_RETRIEVAL_SCORE
        ):

            filtered_results.append(r)

    # =====================================================
    # FALLBACK
    # =====================================================

    if len(filtered_results) == 0:

        filtered_results = retrieval_results[:2]

    # =====================================================
    # LIMIT CONTEXT
    # =====================================================

    filtered_results = filtered_results[
        :settings.MAX_CONTEXT_RESULTS
    ]

    # =====================================================
    # MEMORY DECISION
    # =====================================================

    memory_context = (
        "No conversation memory."
    )

    use_memory = False

    if len(filtered_results) == 0:

        use_memory = True

    else:

        top_score = filtered_results[0].get(
            "final_score",
            0
        )

        if top_score < 0.40:

            use_memory = True

    # =====================================================
    # BUILD MEMORY CONTEXT
    # =====================================================

    if use_memory and len(memory) > 0:

        memory_context = build_memory_context(
            memory
        )

    # =====================================================
    # LOG RETRIEVAL
    # =====================================================

    log_retrieval(
        query=query,
        retrieval_results=filtered_results
    )

    # =====================================================
    # DEBUG RETRIEVAL
    # =====================================================

    if settings.DEBUG:

        print("\n" + "=" * 80)
        print("RETRIEVAL RESULTS")
        print("=" * 80)

        for idx, r in enumerate(filtered_results):

            print(f"\nRESULT {idx+1}")

            print("-" * 50)

            print(
                "PAGE:",
                r["page"]
            )

            print(
                "SCORE:",
                r.get("score")
            )

            print(
                "RERANK:",
                r.get("rerank_score")
            )

            print(
                "FINAL SCORE:",
                r.get("final_score")
            )

            print("\nTEXT:\n")

            print(
                r["text"][:500]
            )

    # =====================================================
    # BUILD CONTEXT
    # =====================================================

    built = build_context(
        filtered_results
    )

    # =====================================================
    # FINAL PROMPT
    # =====================================================

    prompt = f"""
{SYSTEM_PROMPT}

==============================
QUESTION
==============================

{query}

==============================
DOCUMENT CONTEXT
==============================

{built['context']}

==============================
OPTIONAL MEMORY CONTEXT
==============================

{memory_context}

==============================
ANSWER
==============================
"""

    # =====================================================
    # LOG PROMPT
    # =====================================================

    log_prompt(prompt)

    # =====================================================
    # DEBUG FINAL PROMPT
    # =====================================================

    if settings.DEBUG:

        print("\n" + "=" * 80)
        print("FINAL PROMPT")
        print("=" * 80)

        print(prompt)

        print("=" * 80)

    # =====================================================
    # GENERATE ANSWER
    # =====================================================

    answer = generate(
        prompt=prompt,
        temperature=settings.DEFAULT_TEMPERATURE
    )

    # =====================================================
    # CLEAN ANSWER
    # =====================================================

    clean_answer = (
        answer
        .replace("Sumber:", "")
        .replace("SOURCE:", "")
        .replace("[source]", "")
        .strip()
    )

    # =====================================================
    # HALLUCINATION DETECTION
    # =====================================================

    hallucinated = False

    if settings.ENABLE_HALLUCINATION_GUARD:

        hallucinated = detect_hallucination(
            answer=clean_answer,
            retrieval_results=filtered_results
        )

    # =====================================================
    # SOFT HALLUCINATION GUARD
    # =====================================================

    if hallucinated:

        if settings.DEBUG:

            print(
                "\nWARNING: POSSIBLE "
                "HALLUCINATION DETECTED"
            )

        if len(filtered_results) == 0:

            clean_answer = (
                "Informasi tidak ditemukan "
                "pada dokumen."
            )

    # =====================================================
    # LOG RESPONSE
    # =====================================================

    log_response(clean_answer)

    # =====================================================
    # SAVE USER MEMORY
    # =====================================================

    save_message(
        session_id=session_id,
        role="user",
        content=query
    )

    # =====================================================
    # PREVENT MEMORY POLLUTION
    # =====================================================

    invalid_responses = [
        "Informasi tidak ditemukan",
        "tidak ditemukan pada dokumen",
        "tidak ada informasi"
    ]

    should_save = True

    for bad in invalid_responses:

        if bad.lower() in clean_answer.lower():

            should_save = False

            break

    # =====================================================
    # SAVE ASSISTANT MEMORY
    # =====================================================

    if should_save:

        save_message(
            session_id=session_id,
            role="assistant",
            content=clean_answer
        )

    # =====================================================
    # CLEAN CITATIONS
    # =====================================================

    clean_citations = []

    top_citations = built["citations"][:3]

    for c in top_citations:

        clean_citations.append({
            "source": c["source_id"],
            "document": c["document_name"],
            "page": c["page"]
        })

    # =====================================================
    # STOP LATENCY TRACKER
    # =====================================================

    latency = tracker.stop()

    # =====================================================
    # DEBUG MEMORY DECISION
    # =====================================================

    if settings.DEBUG:

        print("\n" + "=" * 80)
        print("MEMORY DECISION")
        print("=" * 80)

        print(
            "USE MEMORY:",
            use_memory
        )

        print(
            "MEMORY SIZE:",
            len(memory)
        )

    # =====================================================
    # DEBUG HALLUCINATION
    # =====================================================

    if settings.DEBUG:

        print("\n" + "=" * 80)
        print("HALLUCINATION")
        print("=" * 80)

        print(
            "DETECTED:",
            hallucinated
        )

    # =====================================================
    # FINAL RESPONSE
    # =====================================================

    return {
        "answer": clean_answer,
        "citations": clean_citations,
        "sources": filtered_results,
        "memory_used": len(memory),
        "memory_injected": use_memory,
        "latency_seconds": latency,
        "hallucination_detected": hallucinated
    }