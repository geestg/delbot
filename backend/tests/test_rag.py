from app.rag.pipelines.rag_pipeline import run_rag_pipeline


query = "Apa penelitian tentang prediksi menggunakan neural network?"

result = run_rag_pipeline(query)

print("\n===== QUERY =====\n")
print(result["query"])

print("\n===== RETRIEVAL RESULTS =====\n")
for doc in result["results"]:
    print(doc)

print("\n===== ANSWER =====\n")
print(result["answer"])