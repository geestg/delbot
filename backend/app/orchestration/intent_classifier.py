def classify_intent(query: str):

    query = query.lower()

    faq_keywords = [
        "jam buka",
        "lokasi",
        "kontak",
        "perpustakaan",
        "siapa"
    ]

    research_keywords = [
        "analisis",
        "research",
        "tren",
        "penelitian",
        "judul",
        "skripsi",
        "paper"
    ]

    if any(word in query for word in faq_keywords):
        return "FAQ"

    if any(word in query for word in research_keywords):
        return "ACADEMIC"

    return "GENERAL"