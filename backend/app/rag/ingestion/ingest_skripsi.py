from uuid import uuid4

from qdrant_client.models import PointStruct

from app.ai.embedding.bge_m3 import generate_embedding
from app.database.qdrant import qdrant_client
from app.rag.ingestion.json_loader import load_json_dataset


COLLECTION_NAME = "skripsi_collection"


data = load_json_dataset(
    "../storage/datasets/skripsi_dataset.json"
)

points = []

for item in data:

    title = item.get("title", "")
    abstract = item.get("abstract", "")

    full_text = f"""
    Title:
    {title}

    Abstract:
    {abstract}
    """

    embedding = generate_embedding(full_text)

    point = PointStruct(

        id=str(uuid4()),

        vector=embedding,

        payload={

            "title": title,
            "author": item.get("author"),
            "year": item.get("year"),
            "prodi": item.get("prodi"),
            "abstract": abstract,
            "url": item.get("url")
        }
    )

    points.append(point)

print(f"TOTAL DATA: {len(points)}")

qdrant_client.upsert(
    collection_name=COLLECTION_NAME,
    points=points
)

print("INGESTION SUCCESS")