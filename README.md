# Retrieval-Augmented Knowledge System

This project implements the retrieval and context preparation stages of a Retrieval-Augmented Generation (RAG) system. It ingests knowledge from user notes and PDF documents, converts that content into vector embeddings, and retrieves the most relevant passages for a question. Retrieved passages include their source names so they can be inspected or provided as context to a language model.

The current application returns retrieved passages directly; it does not yet generate a synthesized answer with a language model.

## Setup

Use Python 3.12 or newer. From the project directory, create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python rag.py
```

On the first run, Sentence Transformers downloads the `nomic-ai/nomic-embed-text-v1.5` model from Hugging Face. A Hugging Face token is optional; without one, downloads may be rate-limited.

## Knowledge ingestion and retrieval

1. **Ingest notes** — enter text to embed and store as a knowledge item.
2. **Ingest PDFs** — provide a PDF path, such as `documents/chapitre1.1.pdf`. The system extracts text, splits it into overlapping chunks, embeds each chunk, and stores the source path and chunk number as metadata.
3. **Retrieve context** — enter a question. The system embeds the query and returns up to three semantically similar passages with their source names. Results are separated by `***`.
4. **Exit** — quit the application.

Example PDF path when prompted:

```text
documents/cven.pdf
```

## How search works

```text
Note or PDF
    → PDF text extraction (PDFs only)
    → text chunks (500 words, with 50 words of overlap)
    → document embeddings
    → local ChromaDB collection

Question
    → query embedding
    → nearest matching passages
    → passage text and source name
```

The ChromaDB database is stored in `chroma_db/`. PDF paths are recorded as source names; notes are recorded as `Saved note`. PDFs containing only scanned images may need OCR before their text can be searched.
