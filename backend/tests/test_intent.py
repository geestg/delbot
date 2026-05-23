from app.orchestration.intent_classifier import classify_intent

query_1 = "Jam buka perpustakaan"

query_2 = "Analisis tren NLP 2024"

query_3 = "Halo DELBot"

print(classify_intent(query_1))
print(classify_intent(query_2))
print(classify_intent(query_3))