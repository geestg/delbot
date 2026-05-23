from app.orchestrator.query_router import (
    classify_query
)

queries = [

    "Jam buka perpustakaan?",

    "Buat judul skripsi AI",

    "Analisis tren NLP",

    "Ringkas dokumen ini",

    "Apa fungsi Qdrant?"
]

for q in queries:

    result = classify_query(q)

    print("\nQUERY:", q)

    print("ROUTE:", result)