\# Hybrid RAG Document Intelligence System



A Python-based document question-answering system that uses Retrieval-Augmented Generation (RAG) to answer questions from uploaded PDF documents.



\## Features



\- PDF text extraction using PyMuPDF

\- Text chunking with overlap

\- Embedding generation using Ollama

\- PostgreSQL storage with pgvector

\- Dense vector similarity search

\- BM25 keyword search

\- Hybrid retrieval using Reciprocal Rank Fusion (RRF)

\- LLM-based reranking

\- Context-based answer generation

\- Source references with page numbers

\- REST API using FastAPI



\## Technology Stack



\- Python

\- FastAPI

\- PostgreSQL

\- pgvector

\- Ollama

\- nomic-embed-text

\- llama3.2:3b

\- BM25

\- PyMuPDF



\## Project Workflow



1\. Upload a PDF document.

2\. Extract and split its text into chunks.

3\. Generate embeddings using Ollama.

4\. Store chunks and embeddings in PostgreSQL.

5\. Retrieve relevant chunks using vector search and BM25.

6\. Combine and rerank retrieved results.

7\. Generate an answer using the retrieved context.

8\. Return the answer with source page references.



\## Setup



\### 1. Install dependencies



```bash

pip install -r requirements.txt

```



\### 2. Configure environment variables



Create a `.env` file and configure your PostgreSQL connection:



```env

DATABASE\_URL=your\_postgresql\_connection\_url

```



\### 3. Configure Ollama



Install Ollama and download the required models:



```bash

ollama pull nomic-embed-text

ollama pull llama3.2:3b

```



\### 4. Run the application



```bash

python -m uvicorn app.main:app --reload

```



\## API Documentation



Once the application is running, open:



`http://127.0.0.1:8000/docs`



\## API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | `/` | Application status |

| GET | `/health` | Health check |

| POST | `/upload-pdf` | Upload and process PDF |

| POST | `/ask` | Ask questions about a document |



\## Author



\*\*Abhinav Aniyan\*\*



AI Developer | BCA – Artificial Intelligence, Cloud Computing \& DevOps

