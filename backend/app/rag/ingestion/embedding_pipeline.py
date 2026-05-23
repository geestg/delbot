from qdrant_client.models import (
    PointStruct,
    VectorParams,
    Distance
)

from app.core.qdrant import (
    qdrant_client
)

from app.ai.embedding.bge_m3 import (
    embed_text
)


# =========================================
# COLLECTION
# =========================================

COLLECTION_NAME = "documents"


# =========================================
# CREATE COLLECTION IF NOT EXISTS
# =========================================

def ensure_collection():

    collections = qdrant_client.get_collections()

    exists = False

    for collection in collections.collections:

        if collection.name == COLLECTION_NAME:

            exists = True
            break

    if not exists:

        print("CREATING COLLECTION...")

        qdrant_client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=1024,
                distance=Distance.COSINE
            )
        )

        print("COLLECTION CREATED")


# =========================================
# INGEST CHUNKS
# =========================================

def ingest_chunks(chunks):

    # =====================================
    # ENSURE COLLECTION
    # =====================================

    ensure_collection()

    points = []

    for idx, chunk in enumerate(chunks):

        # =================================
        # EMBEDDING
        # =================================

        embedding = embed_text(
            chunk.text
        )

        # =================================
        # PAYLOAD
        # =================================

        payload = {
            "text": chunk.text,
            **chunk.metadata
        }

        # =================================
        # BUILD POINT
        # =================================

        points.append(
            PointStruct(
                id=idx,
                vector=embedding,
                payload=payload
            )
        )

    # =====================================
    # UPSERT
    # =====================================

    qdrant_client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(f"UPSERTED {len(points)} CHUNKS")