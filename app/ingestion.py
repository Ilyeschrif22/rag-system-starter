import hashlib

from app.embeddings import generate_document_embedding
from app.database import collection
from app.document_reader import extract_text_from_pdf
from app.chunking import split_text


def add_document(text):
    document_id = hashlib.md5(text.encode()).hexdigest()

    embedding = generate_document_embedding(text)

    collection.upsert(
        ids=[document_id],
        documents=[text],
        embeddings=[embedding],
        metadatas=[{"source": "Saved note"}]
    )

    return document_id


"""Extract a PDF's text, embed its chunks, and store them with source metadata."""
def add_pdf(file_path):
    text = extract_text_from_pdf(file_path)

    chunks = split_text(text)

    for index, chunk in enumerate(chunks):
        document_id = hashlib.md5(
            f"{file_path}_{index}_{chunk}".encode()
        ).hexdigest()

        embedding = generate_document_embedding(chunk)

        collection.upsert(
            ids=[document_id],
            documents=[chunk],
            embeddings=[embedding],
            metadatas=[{"source": file_path, "chunk": index}]
        )

    return len(chunks)
