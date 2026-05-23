def build_context(results):

    context = ""

    citations = []

    for idx, result in enumerate(results):

        source_id = idx + 1

        context += f"""
SOURCE {source_id}

Document: {result['document_name']}
Page: {result['page']}

Content:
{result['text']}

====================
"""

        citations.append({
            "source_id": source_id,
            "document_name": result["document_name"],
            "page": result["page"],
            "chunk_index": result["chunk_index"],
            "score": result["score"],
            "rerank_score": result["rerank_score"],
            "text": result["text"][:300]
        })

    return {
        "context": context,
        "citations": citations
    }