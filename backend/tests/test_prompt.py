from app.rag.retrieval.context_builder import build_context
from app.rag.pipelines.prompt_builder import build_prompt


query = "Ide penelitian CNN untuk budaya Batak"

context = build_context(query)

prompt = build_prompt(
    query=query,
    context=context
)

print(prompt)