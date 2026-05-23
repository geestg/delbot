from app.database.qdrant import qdrant_client

COLLECTION = "documents"

qdrant_client.delete_collection(
    collection_name=COLLECTION
)

print("COLLECTION RESET")