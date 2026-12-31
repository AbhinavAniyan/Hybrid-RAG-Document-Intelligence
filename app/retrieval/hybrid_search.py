from app.retrieval.reranking_service import rerank_chunks
from app.retrieval.vector_search import search_similar_chunks
from app.retrieval.bm25_search import search_bm25


def hybrid_search(
    query: str,
    document_id: int,
    limit: int = 3,
    k: int = 60
) -> list[dict]:

    vector_results = search_similar_chunks(
        query,
        document_id,
        limit=limit
    )

    bm25_results = search_bm25(
        query,
        document_id,
        limit=limit
    )

    scores = {}
    chunks = {}

    # Add dense vector search rankings
    for rank, result in enumerate(vector_results, start=1):
        chunk_id = result["chunk_id"]

        scores[chunk_id] = scores.get(chunk_id, 0) + 1 / (k + rank)
        chunks[chunk_id] = result

    # Add BM25 search rankings
    for rank, result in enumerate(bm25_results, start=1):
        chunk_id = result["chunk_id"]

        scores[chunk_id] = scores.get(chunk_id, 0) + 1 / (k + rank)
        chunks[chunk_id] = result

    ranked_chunks = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return rerank_chunks(
        query=query,
        chunks=[
            {
                **chunks[chunk_id],
                "hybrid_score": score
            }
            for chunk_id, score in ranked_chunks
        ],
        limit=limit
    )
