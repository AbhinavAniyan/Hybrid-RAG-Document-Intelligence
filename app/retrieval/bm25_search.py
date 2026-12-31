
import re
from rank_bm25 import BM25Okapi
from app.database.connection import get_connection


def tokenize(text: str) -> list[str]:
    return re.findall(r"\b\w+\b", text.lower())


def search_bm25(
    query: str,
    document_id: int,
    limit: int = 3
) -> list[dict]:

    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT chunk_id, page_number, content
                FROM document_chunks
                WHERE document_id = %s;
                """,
                (document_id,)
            )

            rows = cursor.fetchall()

    if not rows:
        return []

    tokenized_chunks = [
        tokenize(row[2]) for row in rows
    ]

    bm25 = BM25Okapi(tokenized_chunks)
    query_tokens = tokenize(query)

    scores = bm25.get_scores(query_tokens)

    ranked_results = sorted(
        zip(rows, scores),
        key=lambda item: item[1],
        reverse=True
    )

    return [
        {
            "chunk_id": row[0],
            "page_number": row[1],
            "content": row[2],
            "score": float(score)
        }
        for row, score in ranked_results[:limit]
    ]
