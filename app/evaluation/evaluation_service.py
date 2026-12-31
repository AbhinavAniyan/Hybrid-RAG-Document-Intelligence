
from app.retrieval.hybrid_search import hybrid_search
from app.services.answer_generation_service import generate_answer


def evaluate_rag(query: str, document_id: int) -> dict:

    chunks = hybrid_search(query, document_id)

    answer = generate_answer(query, chunks)

    return {
        "question": query,
        "answer": answer,
        "retrieved_chunks": len(chunks),
        "sources_found": len({
            chunk["page_number"] for chunk in chunks
        }),
        "evaluation_status": (
            "Passed" if chunks and answer else "Failed"
        )
    }


if __name__ == "__main__":

    result = evaluate_rag(
        "What machine learning project did I build?",
        1
    )

    print(result)
