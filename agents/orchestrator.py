from agents.rag_agent import rag_agent
from agents.operations_agent import operations_agent


def classify_intent(query):
    query = query.lower()

    if "book" in query or "reserve" in query or "table" in query:
        return "operations"

    return "rag"


def validate_response(response):
    if not response or len(response.strip()) < 5:
        return "Sorry, I couldn't find a reliable answer."
    return response


def orchestrator(query, memory):
    query_lower = query.lower()

    #load conversation history
    history = memory.get_context()

    last_user_msg = ""
    for msg in reversed(history):
        if msg["role"] == "user" and msg["message"] != query:
            last_user_msg = msg["message"].lower()
            break

    #handle follow-up questions
    if "it" in query_lower or "that" in query_lower:
        if last_user_msg:
            query = last_user_msg + " " + query

    #classify
    intent = classify_intent(query)

    #route to RAG
    if intent == "rag":
        response = rag_agent(query)
        return validate_response(response)

    #route to operations
    elif intent == "operations":
        response = operations_agent(query, last_user_msg)
        return validate_response(response)