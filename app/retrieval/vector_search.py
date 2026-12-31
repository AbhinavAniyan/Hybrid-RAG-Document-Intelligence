from pgvector import Vector
from app.database.connection import get_connection
from app.services.embedding_service import generate_embeddings


def search_similar_chunks(
    query: str,
    document_id: int,
    limit: int = 3
) -> list[dict]:
    """
    Find the most relevant document chunks using vector similarity.
    """

    query_embedding = Vector(generate_embeddings(query))

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    chunk_id,
                    page_number,
                    content,
                    embedding <=> %s AS distance
                FROM document_chunks
                WHERE document_id = %s
                ORDER BY embedding <=> %s
                LIMIT %s;
                """,
                (
                    query_embedding,
                    document_id,
                    query_embedding,
                    limit
                )
            )

            results = cursor.fetchall()

    return [
        {
            "chunk_id": row[0],
            "page_number": row[1],
            "content": row[2],
            "distance": float(row[3])
        }
        for row in results
    ]
