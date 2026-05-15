# RAG-Based AI Support Assistant

This is a RAG-based customer support chatbot built using Streamlit, Groq API, FAISS, and sentence-transformers.

## Features

- Upload PDF support documents
- Extract and chunk document text
- Generate embeddings using sentence-transformers
- Store embeddings in FAISS vector index
- Retrieve relevant document chunks
- Generate answers using Groq API
- Escalate complex queries to human support

## Tech Stack

- Python
- Streamlit
- Groq API
- FAISS
- Sentence Transformers
- pypdf

## How It Works

User question → document retrieval → relevant context → Groq LLM → final answer

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py