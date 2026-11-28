from app.embeddings import generate_query_embedding
from app.database import collection


def search_documents(question, n_results=3):
    query_embedding = generate_query_embedding(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(n_results, collection.count()),
        include=["documents", "metadatas"]
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    return [
        {
            "document": document,
            "source": (metadata or {}).get("source", "Unknown source"),
        }
        for document, metadata in zip(documents, metadatas)
    ]
