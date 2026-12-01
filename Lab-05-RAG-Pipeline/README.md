# Lab 05 – RAG Pipeline

## Overview

This project implements a Retrieval-Augmented Generation (RAG) system using Large Language Models (LLMs).

The system allows users to ask questions from PDF documents and receive answers based on the retrieved document content.

## Technologies Used

- Python
- LangChain
- ChromaDB
- Ollama
- Streamlit
- Sentence Transformers

## Main Features

- PDF document loading
- Text extraction and chunking
- Text embeddings
- ChromaDB vector storage
- Semantic document retrieval
- LLM-based question answering
- PDF document upload
- Interactive Streamlit chatbot

  ## Retrieval Configuration

- Retrieval Method: Hybrid Search
- Vector Retrieval: ChromaDB
- Keyword Retrieval: BM25
- Retrieval Top-K: 10
- Language Model: Llama 3.2 (3B)
- Embedding Model: Qwen3-Embedding (0.6B)

## Project Structure

- `src/` – Python source code modules
- `notebooks/` – Practical notebooks
- `screenshots/` – Project screenshots
- `app.py` – Streamlit application
- `requirements.txt` – Project dependencies

## How to Run

1. Install the required dependencies:

   `pip install -r requirements.txt`

2. Start the Streamlit application:

   `streamlit run app.py`

## Status

Completed – Lab Sheet 05 RAG Pipeline Practical.

