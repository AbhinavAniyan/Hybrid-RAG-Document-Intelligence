import os
import requests
from dotenv import load_dotenv

load_dotenv()

ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")
API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")

LLM_MODEL = "@cf/google/gemma-4-26b-a4b-it"


def generate_answer(query: str, chunks: list[dict]) -> str:

    if not chunks:
        return "I couldn't find relevant information in the uploaded document."

    if not ACCOUNT_ID or not API_TOKEN:
        raise ValueError("Cloudflare credentials are missing.")

    context = "\n\n".join(
        f"Page {chunk['page_number']}:\n{chunk['content']}"
        for chunk in chunks
    )

    prompt = f"""
Answer the user's question using only the context below.

If the answer is unavailable, clearly say that the
uploaded document does not contain the information.

Include page references in your answer.

Context:
{context}

Question:
{query}

Answer:
"""

    url = (
        f"https://api.cloudflare.com/client/v4/accounts/"
        f"{ACCOUNT_ID}/ai/run/{LLM_MODEL}"
    )

    response = requests.post(
        url,
        headers={"Authorization": f"Bearer {API_TOKEN}"},
        json={
            "messages": [
                {"role": "user", "content": prompt}
            ]
        },
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    if not result.get("success"):
        raise RuntimeError(f"Cloudflare AI error: {result.get('errors')}")

    return result["result"]["choices"][0]["message"]["content"].strip()
