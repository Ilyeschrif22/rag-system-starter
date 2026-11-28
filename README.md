# RAG System Starter

A Python-based Retrieval-Augmented Generation (RAG) starter project that transforms personal notes and PDF documents into searchable vector embeddings. It uses semantic search to retrieve relevant knowledge based on the meaning of a question rather than exact keyword matching.

The current implementation focuses on document ingestion, embedding generation, vector storage, and semantic retrieval. It returns retrieved passages directly without generating answers using an LLM.

## Pipeline Architecture

The system has two main pipelines:

### 1. Knowledge Ingestion

Converts user notes and PDF documents into vector embeddings and stores them in ChromaDB.

```text
                 KNOWLEDGE INGESTION

       +-------------------+-------------------+
       |                   |                   |
   User Notes          PDF Documents
       |                   |
       |             PDF Text Extraction
       |                   |
       |               Text Chunking
       |                   |
       +-------------------+
                 |
         Document Embedding
                 |
        Nomic Embedding Model
                 |
              ChromaDB
                 |
       Stored Documents & Vectors
```

**Process:**

1. Accept text notes or PDF documents.
2. Extract text from PDFs using PyMuPDF.
3. Split extracted content into overlapping chunks.
4. Generate document embeddings using Nomic.
5. Store the original text, embeddings, and metadata in ChromaDB.

### 2. Question Retrieval

Converts a question into an embedding and searches the vector database for semantically similar passages.

```text
                  QUESTION RETRIEVAL

                 User Question
                       |
                Query Embedding
                       |
              Nomic Embedding Model
                       |
                  Query Vector
                       |
               ChromaDB Search
                       |
               Similarity Ranking
                       |
             Top 3 Relevant Passages
                       |
                Retrieved Context
```

**Process:**

1. Receive a question from the user.
2. Generate a query embedding using Nomic.
3. Search ChromaDB using cosine similarity.
4. Retrieve the three most relevant passages.
5. Return the matching text and source information.

## Tech Stack

- **Python 3.12+** — Application logic
- **Sentence Transformers** — Embedding generation
- **Nomic Embed Text v1.5** — Text embedding model
- **ChromaDB** — Persistent vector database
- **PyMuPDF** — PDF text extraction

## Project Structure

```text
rag-system-starter/
│
├── app/
│   ├── embeddings.py
│   ├── database.py
│   ├── ingestion.py
│   ├── retrieval.py
│   ├── document_reader.py
│   ├── chunking.py
│   └── api.py
│
├── documents/
│   └── example.pdf
│
├── chroma_db/
│
├── rag.py
├── requirements.txt
└── README.md
```

## Setup

Use Python 3.12 or newer.

Clone the repository:

```bash
git clone https://github.com/your-username/rag-system-starter.git
cd rag-system-starter
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the interactive terminal application:

```bash
python rag.py
```

Available operations:

1. Add what you learned.
2. Add a PDF document.
3. Search your knowledge.
4. Exit.

For PDF ingestion, provide a path relative to the project root:

```text
documents/example.pdf
```
