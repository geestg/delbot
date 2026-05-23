def build_prompt(query: str, contexts: list[str]) -> str:
    """
    Build prompt untuk RAG pipeline
    """

    context_text = "\n\n".join(contexts)

    prompt = f"""
Kamu adalah DELBot, AI Academic Assistant.

Jawab pertanyaan user berdasarkan context akademik berikut.

Jika jawaban tidak ditemukan dalam context,
katakan bahwa informasi tidak tersedia.

=====================
CONTEXT:
{context_text}
=====================

PERTANYAAN:
{query}

JAWABAN AKADEMIK:
"""

    return prompt