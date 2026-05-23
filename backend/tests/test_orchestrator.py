from app.orchestrator.main_orchestrator import (
    process_query
)

result = process_query(

    query="Apa fungsi Qdrant?",

    document_id="f03d82b7-7c1a-45c3-879f-d12413abcb74",

    session_id="session_test"
)

print("\n" + "=" * 80)
print("FINAL RESULT")
print("=" * 80)

print(result)