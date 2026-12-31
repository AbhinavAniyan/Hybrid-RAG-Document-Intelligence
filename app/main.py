
import tempfile
import os

from fastapi import FastAPI, UploadFile, File, HTTPException

from app.services.pdf_service import extract_text_from_pdf
from app.services.chunking_service import chunk_text
from app.services.document_embedding_service import embed_chunks
from app.services.answer_generation_service import generate_answer

from app.database.document_repository import save_document
from app.retrieval.hybrid_search import hybrid_search


app = FastAPI(
    title="Hybrid RAG Document Intelligence System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Hybrid RAG System is running!",
        "status": "success"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(await file.read())
            temp_path = temp_file.name

        extracted_text = extract_text_from_pdf(temp_path)

        if not extracted_text:
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF."
            )

        chunks = chunk_text(extracted_text)

        embedded_chunks = embed_chunks(chunks)

        document_id = save_document(
            file.filename,
            embedded_chunks
        )

        return {
            "document_id": document_id,
            "filename": file.filename,
            "status": "success",
            "total_chunks": len(chunks),
            "total_embedded_chunks": len(embedded_chunks),
            "embedding_dimensions": (
                len(embedded_chunks[0]["embedding"])
                if embedded_chunks else 0
            ),
            "message": "Document processed and stored successfully."
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {error}"
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


@app.post("/ask")
def ask_question(query: str, document_id: int):

    try:
        chunks = hybrid_search(
            query=query,
            document_id=document_id
        )

        answer = generate_answer(
            query=query,
            chunks=chunks
        )

        return {
            "question": query,
            "answer": answer,
            "sources": [
                {
                    "chunk_id": chunk["chunk_id"],
                    "page_number": chunk["page_number"]
                }
                for chunk in chunks
            ]
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Question answering failed: {error}"
        )
