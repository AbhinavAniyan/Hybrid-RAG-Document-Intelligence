# Hybrid RAG Document Intelligence System

An AI-powered document question-answering system that uses Hybrid Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate context-based answers from uploaded PDF documents.

### Live Deployment

- **Live API:** https://hybrid-rag-api-abhinav.vercel.app/
- **Swagger Documentation:** https://hybrid-rag-api-abhinav.vercel.app/docs

### Key Features
- PDF text extraction and chunking
- 768-dimensional document embeddings
- PostgreSQL with pgvector
- Vector and BM25 keyword search
- Hybrid retrieval and reranking
- Context-based AI answer generation
- Source references with page numbers
- REST API with FastAPI and Swagger UI

### Tech Stack
Python · FastAPI · PostgreSQL · Neon · pgvector · Cloudflare Workers AI · BM25 · PyMuPDF


### Live Deployment

- **Live API:** https://hybrid-rag-api-abhinav.vercel.app/
- **API Documentation (Swagger):** https://hybrid-rag-api-abhinav.vercel.app/docs
- **GitHub Repository:** https://github.com/AbhinavAniyan/Hybrid-RAG-Document-Intelligence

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

AI Developer | BCA – Artificial Intelligence, Cloud Computing & DevOps

[GitHub](https://github.com/AbhinavAniyan) · [LinkedIn](https://linkedin.com/in/abhinav-aniyan-3b968538a)
