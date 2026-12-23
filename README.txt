# Pakistan Law RAG Assistant

## Files
- config.py: paths, settings and environment variables
- ingest.py: PDF extraction and chunking
- vector_store.py: embeddings and ChromaDB
- rag.py: retrieval and Groq answer generation
- app.py: Streamlit chat interface

## Setup
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Create a virtual environment:
   `python -m venv .venv`
4. Activate it on Windows:
   `.venv\\Scripts\\activate`
5. Install dependencies:
   `python -m pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and add your Groq API key.
7. Put the two PDF files inside `data/`.
8. Build the index:
   `python ingest.py`
9. Start the app:
   `streamlit run app.py`

The first run downloads the sentence-transformer embedding model.
Do not upload or commit your `.env` file. Keep your API key private.

This project answers from the supplied PDFs only. It does not verify
whether the documents contain the latest amendments or current law.
