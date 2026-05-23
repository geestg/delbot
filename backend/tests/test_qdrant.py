from app.database.qdrant import qdrant_client

collections = qdrant_client.get_collections()

print(collections)