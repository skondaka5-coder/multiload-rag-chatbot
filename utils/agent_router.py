try:
    import ollama
except ImportError:
    ollama = None 

from utils.retriever import search


def get_llm(provider="Ollama"):
    return {"provider": provider}


def coordinator(vectordb, llm, query, k=3, validate=False):
    docs = search(query, vectordb, k=k)

    context = "\n\n".join([d["snippet"] for d in docs])

    if not context.strip():
        return {
            "answer": "No relevant information found in the document.",
            "sources": docs,
            "validation": None,
        }

    prompt = f"""
You are a helpful assistant.

Use ONLY the document context below to answer the question.

DOCUMENT:
{context}

QUESTION:
{query}

ANSWER:
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    answer = response["message"]["content"]

    validation = None

    if validate:
        validation = "Generated using Ollama + RAG"

    return {
        "answer": answer,
        "sources": docs,
        "validation": validation,
    }
