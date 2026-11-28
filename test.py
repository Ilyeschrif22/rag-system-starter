import chromadb
import hashlib
from sentence_transformers import SentenceTransformer



text = input("Enter what you learned: ")

document_id = hashlib.md5(text.encode()).hexdigest()

model = SentenceTransformer("nomic-ai/nomic-embed-text-v1.5", trust_remote_code=True)

embedding = model.encode(
    f"search_document: {text}",
    normalize_embeddings=True,
).tolist()


#embedding characteristics
print("ID:", document_id)
print("Embedding length:", len(embedding))
print("First 5 numbers:", embedding[:5])


#init chromadb db vector
client = chromadb.PersistentClient(path="./chroma_db")


collection = client.get_or_create_collection(
    name="language_learning",
    metadata={"hnsw:space": "cosine"}
)


#storing into chromadb
collection.upsert(
    ids=[document_id],
    documents=[text],
    embeddings=[embedding]
)

print("Successfully saved!")
print("Total documents:", collection.count())



#related answers
while True:
    question = input("\nSearch for related information (or 'exit'): ")

    if question.lower() == "exit":
        break

    if not question.strip():
        continue

    query_embedding = model.encode(
        f"search_query: {question}",
        normalize_embeddings=True
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    print("\nRelated documents:")

    for document in results["documents"][0]:
        print("-", document)