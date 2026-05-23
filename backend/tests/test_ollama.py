from app.ai.llm.ollama_client import generate

response = generate(
    "Jelaskan apa itu AI."
)

print(response)