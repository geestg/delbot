# =========================================================
# QUERY ROUTER
# =========================================================

def classify_query(
    query: str
):

    q = query.lower()

    # =====================================================
    # FAQ
    # =====================================================

    faq_keywords = [
        "jam buka",
        "lokasi",
        "alamat",
        "kontak",
        "perpustakaan buka",
        "faq"
    ]

    # =====================================================
    # DOCUMENT RAG
    # =====================================================

    rag_keywords = [
        "apa isi",
        "jelaskan dokumen",
        "ringkas",
        "dokumen",
        "pdf",
        "penelitian",
        "skripsi"
    ]

    # =====================================================
    # TITLE GENERATION
    # =====================================================

    title_keywords = [
        "judul skripsi",
        "judul penelitian",
        "buat judul",
        "rekomendasi judul"
    ]

    # =====================================================
    # ANALYTICS
    # =====================================================

    analytics_keywords = [
        "tren penelitian",
        "topik populer",
        "research gap",
        "analisis"
    ]

    # =====================================================
    # FAQ
    # =====================================================

    for k in faq_keywords:

        if k in q:

            return "FAQ"

    # =====================================================
    # TITLE GENERATION
    # =====================================================

    for k in title_keywords:

        if k in q:

            return "TITLE_GENERATION"

    # =====================================================
    # ANALYTICS
    # =====================================================

    for k in analytics_keywords:

        if k in q:

            return "ANALYTICS"

    # =====================================================
    # DOCUMENT RAG
    # =====================================================

    for k in rag_keywords:

        if k in q:

            return "DOCUMENT_RAG"

    # =====================================================
    # DEFAULT
    # =====================================================

    return "GENERAL_RAG"