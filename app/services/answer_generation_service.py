
import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
LLM_MODEL = "llama3.2:3b"


def generate_answer(query: str, chunks: list[dict]) -> str:

    if not chunks:
        return "I couldn't find relevant information in the uploaded document."

    context = "\n\n".join(
        f"Page {chunk['page_number']}:\n{chunk['content']}"
        for chunk in chunks
    )

    prompt = f"""
You are a document question-answering assistant.

Answer the user's question using only the context below.

If the answer is not available in the context, clearly say that
the uploaded document does not contain the information.

Include page references in your answer.

Context:
{context}

Question:
{query}

Answer:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"].strip()
