from app.ai.reranker.bge_reranker import rerank_results

results = [
    {
        "text": "Qdrant menyimpan embedding vector."
    },
    {
        "text": "Redis digunakan untuk cache."
    }
]

reranked = rerank_results(
    query="Apa fungsi Qdrant?",
    results=results
)

print(reranked)