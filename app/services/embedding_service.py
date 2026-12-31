import os
import requests
from dotenv import load_dotenv

load_dotenv()

ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")
API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")

EMBEDDING_MODEL = "@cf/baai/bge-base-en-v1.5"


def generate_embeddings(text: str) -> list[float]:

    if not ACCOUNT_ID or not API_TOKEN:
        raise ValueError("Cloudflare credentials are missing.")

    url = (
        f"https://api.cloudflare.com/client/v4/accounts/"
        f"{ACCOUNT_ID}/ai/run/{EMBEDDING_MODEL}"
    )

    response = requests.post(
        url,
        headers={"Authorization": f"Bearer {API_TOKEN}"},
        json={"text": text},
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    if not result.get("success"):
        raise RuntimeError(f"Cloudflare AI error: {result.get('errors')}")

    embedding = result["result"]["data"][0]

    if len(embedding) != 768:
        raise ValueError("Unexpected embedding dimensions.")

    return embedding
