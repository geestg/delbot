def build_metadata(
    document_id: str,
    document_name: str,
    page: int,
    chunk_index: int,
):

    return {
        "document_id": document_id,
        "document_name": document_name,
        "page": page,
        "chunk_index": chunk_index,
    }