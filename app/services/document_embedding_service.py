
from app.services.embedding_service import generate_embeddings


def embed_chunks(chunks: list[dict]) -> list[dict]:
    embedded_chunks = []

    for chunk in chunks:
        embedding = generate_embeddings(chunk["text"])

        embedded_chunks.append({
            **chunk,
            "embedding": embedding
        })

    return embedded_chunks
