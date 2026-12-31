
from app.database.connection import get_connection


def save_document(filename: str, chunks: list[dict]) -> int:
    """
    Save document details and its embedded chunks in PostgreSQL.
    Returns the document ID.
    """

    with get_connection() as conn:
        with conn.cursor() as cursor:

            # Save document information
            cursor.execute(
                """
                INSERT INTO documents (filename)
                VALUES (%s)
                RETURNING id;
                """,
                (filename,)
            )

            document_id = cursor.fetchone()[0]

            # Save each chunk and its embedding
            for chunk in chunks:
                cursor.execute(
                    """
                    INSERT INTO document_chunks
                    (document_id, chunk_id, page_number, content, embedding)
                    VALUES (%s, %s, %s, %s, %s);
                    """,
                    (
                        document_id,
                        chunk["chunk_id"],
                        chunk["page_number"],
                        chunk["text"],
                        chunk["embedding"]
                    )
                )

        conn.commit()

    return document_id
