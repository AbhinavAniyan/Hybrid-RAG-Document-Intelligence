# Hybrid RAG Document Intelligence System

An AI-powered document question-answering system that uses Hybrid Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate answers from uploaded PDF documents.

### Key Features
- PDF text extraction and chunking
- Document embedding generation
- PostgreSQL with pgvector
- Vector and BM25 keyword search
- Hybrid retrieval and reranking
- Context-based answer generation
- Source references with page numbers
- REST API with FastAPI and Swagger UI

### Tech Stack
Python · FastAPI · PostgreSQL · pgvector · Ollama · BM25 · PyMuPDF

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/upload-pdf` | Upload and process PDF |
| POST | `/ask` | Ask questions about documents |

### Run Locally

```bash
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

API Documentation: `http://127.0.0.1:8000/docs`

### Author
**Abhinav Aniyan**
