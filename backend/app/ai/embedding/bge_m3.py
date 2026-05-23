from sentence_transformers import SentenceTransformer

MODEL_NAME = "BAAI/bge-m3"

embedding_model = SentenceTransformer(
    MODEL_NAME,
    device="cpu"
)

def embed_text(text: str):

    embedding = embedding_model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding.tolist()


def embed_texts(texts: list[str]):

    embeddings = embedding_model.encode(
        texts,
        normalize_embeddings=True
    )

    return embeddings.tolist()