import os
import re
import requests
from dotenv import load_dotenv

load_dotenv()

ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")
API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")

LLM_MODEL = "@cf/google/gemma-4-26b-a4b-it"


def rerank_chunks(
    query: str,
    chunks: list[dict],
    limit: int = 3
) -> list[dict]:

    if not chunks:
        return []

    if not ACCOUNT_ID or not API_TOKEN:
        raise ValueError("Cloudflare credentials are missing.")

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

Rank all chunks from most relevant to least relevant.

Return ONLY comma-separated chunk numbers.
Example: 2, 1, 3

Do not include explanations or other text.
"""

    url = (
        f"https://api.cloudflare.com/client/v4/accounts/"
        f"{ACCOUNT_ID}/ai/run/{LLM_MODEL}"
    )

    response = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {API_TOKEN}"
        },
        json={
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "chat_template_kwargs": {
                "enable_thinking": False
            }
        },
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    if not result.get("success"):
        raise RuntimeError(
            f"Cloudflare reranking error: {result.get('errors')}"
        )

    generated_text = (
        result["result"]["choices"][0]["message"]["content"]
    )

    ranked_numbers = [
        int(number)
        for number in re.findall(r"\b\d+\b", generated_text)
    ]

    ranked_chunks = []
    seen = set()

    for number in ranked_numbers:
        if 1 <= number <= len(chunks) and number not in seen:
            ranked_chunks.append(chunks[number - 1])
            seen.add(number)

    # Preserve any chunks omitted by the model.
    for index, chunk in enumerate(chunks, start=1):
        if index not in seen:
            ranked_chunks.append(chunk)

    return ranked_chunks[:limit]
