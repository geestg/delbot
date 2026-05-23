from app.rag.retrieval.search import search_documents

results = search_documents(
    "machine learning untuk prediksi"
)

for r in results:
    print(r.payload)