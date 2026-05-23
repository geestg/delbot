from functools import lru_cache

from app.ai.embedding.bge_m3 import (
    embedding_model
)


@lru_cache(maxsize=10000)
def cached_embedding(text: str):

    embedding = embedding_model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding