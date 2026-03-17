
# Apartment Lease / Housing FAQ Bot

## Overview
This project is a retrieval-based assistant that helps answer tenant questions using apartment lease documents. It loads documents, splits them into chunks, converts them into embeddings, stores them in a local Chroma vector database, and retrieves the most relevant sections for a user query.

## Use Case
This assistant is designed to answer questions about apartment leases such as rent, due dates, lease terms, fees, and policies. It only answers based on the uploaded documents.

## Features
- Loads PDF documents (apartment lease)
- Splits documents into overlapping chunks
- Uses local HuggingFace embeddings (no API required)
- Stores vectors in a local Chroma database
- Retrieves top relevant sections for a query
- Displays source file and page number

## How to Run
1. Install dependencies:
   pip install -r requirements.txt

2. Run ingestion:
   python ingest.py

3. Run the chatbot:
   python app.py

## Chunking Strategy
I used a chunk size of 800 characters with 150 characters overlap. This keeps enough context in each chunk while improving retrieval accuracy. Overlap helps preserve meaning across chunk boundaries.

## Design Decisions
- Used ChromaDB for local vector storage
- Used HuggingFace embeddings to avoid API usage
- Used top-3 retrieval for simplicity
- Returned raw document sections to ensure answers are grounded in the lease

## Files
- ingest.py → builds vector database
- app.py → runs chatbot
- data/ → contains lease document
- chroma_db/ → stores embeddings