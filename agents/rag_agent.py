from rag.retriever import get_retriever

retriever = get_retriever()


def filter_context(docs, query):
    query_words = query.lower().split()
    filtered_docs = []

    for d in docs:
        content = d.page_content.lower()

        if any(word in content for word in query_words):
            filtered_docs.append(d)

    return filtered_docs if filtered_docs else docs


def rag_agent(query):
    docs = retriever.invoke(query)

    #prevent hallucination
    if not docs:
        return "Sorry, I couldn't find information about that."

    #context filtering
    docs = filter_context(docs, query)

    context = "\n\n".join([d.page_content for d in docs[:2]])
    query_lower = query.lower()

    #handle price queries
    price_keywords = ["price", "cost", "how much", "£"]

    if any(word in query_lower for word in price_keywords):
        lines = context.split("\n")

        for line in lines:
            if "£" in line:
                return f"💰 {line.strip()}"

    return f"""
🍽️ NovaBite Assistant

Based on our menu and policies:

{context}

💡 Answer derived from restaurant knowledge base.
"""