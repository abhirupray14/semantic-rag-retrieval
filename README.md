# Semantic RAG & Vector Search Assessment

## Project Overview

This project implements a local Retrieval-Augmented Generation (RAG)
pipeline with semantic vector search and AI-enhanced retrieval.

---

# Features

- Raw text ingestion
- Sliding-window chunking
- Embedding generation
- FAISS vector indexing
- Semantic similarity search
- Query expansion
- Benchmark evaluation
- Mocked Vertex AI services

---

# Architecture

Document
    ↓
Chunking
    ↓
Embedding Generation
    ↓
FAISS Vector Store
    ↓
Retriever
    ↓
Strategy A / Strategy B
    ↓
Benchmark Evaluation

---

# Similarity Metric Choice

Cosine similarity was selected because semantic embeddings are
direction-sensitive rather than magnitude-sensitive.

FAISS cosine similarity was implemented using:
- vector normalization
- IndexFlatIP

Euclidean distance was also supported for comparison.

---

# Production Migration to Vertex AI

Local Components → Production Components

- SentenceTransformers → Vertex AI Embeddings
- FAISS → Vertex AI Matching Engine
- MockGenerativeModel → Gemini API

Potential production improvements:
- metadata filtering
- distributed indexing
- hybrid retrieval
- reranking
- streaming ingestion

---

# Running the Project

python -m app.main

---

# Running Tests

pytest