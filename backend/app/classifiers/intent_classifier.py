from enum import Enum


class QueryIntent(Enum):

    FAQ = "faq"

    SMALL_TALK = "small_talk"

    ACADEMIC_QA = "academic_qa"

    DOCUMENT_QA = "document_qa"

    RECOMMENDATION = "recommendation"

    ANALYTICS = "analytics"


class IntentClassifier:

    def classify(self, query: str):

        query = query.lower()

        faq_keywords = [
            "apa itu",
            "siapa",
            "dimana",
            "kapan",
            "jelaskan"
        ]

        academic_keywords = [
            "penelitian",
            "jurnal",
            "skripsi",
            "paper",
            "metode",
            "neural network",
            "deep learning"
        ]

        document_keywords = [
            "ringkas pdf",
            "ringkas dokumen",
            "upload file",
            "analisis pdf"
        ]

        if any(k in query for k in faq_keywords):
            return QueryIntent.FAQ

        if any(k in query for k in academic_keywords):
            return QueryIntent.ACADEMIC_QA

        if any(k in query for k in document_keywords):
            return QueryIntent.DOCUMENT_QA

        return QueryIntent.SMALL_TALK