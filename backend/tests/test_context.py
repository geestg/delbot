from app.rag.retrieval.context_builder import build_context


query = "CNN untuk budaya lokal"

context = build_context(query)

print(context)