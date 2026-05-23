from app.orchestration.intent_classifier import classify_intent


def route_task(query: str):

    intent = classify_intent(query)

    if intent == "FAQ":

        return {
            "intent": intent,
            "model": "SLM",
            "pipeline": "quick_response"
        }

    elif intent == "ACADEMIC":

        return {
            "intent": intent,
            "model": "LLM",
            "pipeline": "rag_pipeline"
        }

    else:

        return {
            "intent": intent,
            "model": "SLM",
            "pipeline": "general_chat"
        }