from sentence_transformers import SentenceTransformer

from qdrant_client import QdrantClient
from qdrant_client.models import Filter, FieldCondition, MatchValue


embedding_model = SentenceTransformer(
    "BAAI/bge-m3"
)

client = QdrantClient(
    host="localhost",
    port=6333
)

COLLECTION_NAME = "documents"


def search_documents(
    query: str,
    top_k: int = 2,
    document_name: str = None
):

    query_vector = embedding_model.encode(
        query
    ).tolist()

    search_filter = None

    # filter by document
    if document_name:

        search_filter = Filter(
            must=[
                FieldCondition(
                    key="document_name",
                    match=MatchValue(
                        value=document_name
                    )
                )
            ]
        )

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=top_k,
        query_filter=search_filter
    )

    return results.points