# RAG, VectorDB & Document AI 📚

![RAG](https://img.shields.io/badge/architecture-RAG-purple.svg)
![FAISS](https://img.shields.io/badge/vector--db-FAISS-blue.svg)
![Qdrant](https://img.shields.io/badge/vector--db-Qdrant-red.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)

## 📖 Project Overview
This repository is a comprehensive implementation of **Retrieval-Augmented Generation (RAG)** and Document Intelligence. It provides the full engineering pipeline for transforming unstructured documents (PDFs, Legal Contracts) into searchable, queryable knowledge bases using state-of-the-art vector databases and embedding models.

## 🚀 Problem Statement
Generic LLMs lack access to private or recent data, leading to hallucinations. This project provides a production-ready solution for "Chat with your Data" by building a robust ingestion pipeline that handles document parsing, semantic chunking, and efficient vector retrieval.

## ✨ Features
- **Multi-Source Ingestion**: Support for PDF parsing via `PyPDFLoader`.
- **Semantic Chunking**: Optimized `RecursiveCharacterTextSplitter` with tuned overlap for context preservation.
- **Dual VectorStore Support**: Demonstrations of **FAISS** (Local/Fast) and **Qdrant** (Cloud/Scalable).
- **Legal Document Analyzer**: specialized agentic pipeline for risk assessment and clause extraction.

## 📂 Folder Structure
```text
RAG-VectorDB-DocumentAI/
├── document_analyzer/  # Structural extraction from legal docs
├── rag_pipeline/       # End-to-end RAG implementation
├── vector_databases/   # DB connection wrappers
├── faiss_demo/         # Local vector similarity search
├── qdrant_demo/        # Cloud-native vector indexing
├── embeddings/         # Embedding model configurations
├── requirements.txt
└── README.md
```

## 🏗️ Architecture Explanation
1. **Ingestion**: Documents are loaded and split into overlapping chunks (700 chars).
2. **Vectorization**: Chunks are converted into 1536-dimensional vectors using OpenAI's `text-embedding-3-small`.
3. **Indexing**: Vectors are stored in a spatial index (FAISS/Qdrant).
4. **Retrieval**: At query time, the top 4 most relevant chunks are retrieved.
5. **Generation**: The context + query are sent to the LLM to generate a grounded response.

## 🛠️ Technologies Used
- LangChain, OpenAI Embeddings, FAISS, Qdrant Client, PyPDF.

## 🔧 Installation
```bash
pip install -r requirements.txt
# Set OPENAI_API_KEY
python rag_pipeline/main.py
```

## 🔮 Future Improvements
- [ ] Multi-modal RAG (Images/Tables).
- [ ] Re-ranking implementation using Cohere.
- [ ] Support for Hybrid Search (BM25 + Vector).

## 📜 License
MIT License.
