from app.ai.embedding.bge_m3 import embed_text

embedding = embed_text(
    "Apa itu convolutional neural network?"
)

print(len(embedding))