
import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
LLM_MODEL = "llama3.2:3b"


def rerank_chunks(
    query: str,
    chunks: list[dict],
    limit: int = 3
) -> list[dict]:

    if not chunks:
        return []

    documents = "\n\n".join(
        f"CHUNK {index + 1}:\n{chunk['content']}"
        for index, chunk in enumerate(chunks)
    )

    prompt = f"""
You are a document relevance ranking system.

User question:
{query}

Retrieved document chunks:
{documents}

Rank the chunks from most relevant to least relevant.

Return ONLY the chunk numbers in descending relevance order.
Example: 2, 1, 3

Do not include explanations.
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

    result = response.json()["response"]

    ranked_numbers = [
        int(number)
        for number in result.replace(",", " ").split()
        if number.isdigit()
    ]

    ranked_chunks = []

    for number in ranked_numbers:
        if 1 <= number <= len(chunks):
            chunk = chunks[number - 1]

            if chunk not in ranked_chunks:
                ranked_chunks.append(chunk)

    return ranked_chunks[:limit]
