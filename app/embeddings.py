from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "nomic-ai/nomic-embed-text-v1.5",
    trust_remote_code=True
)

#generate embedding
def generate_document_embedding(text):
    return model.encode(
        f"search_document: {text}",
        normalize_embeddings=True
    ).tolist()

#fetch embedding throught query
def generate_query_embedding(text):
    return model.encode(
        f"search_query: {text}",
        normalize_embeddings=True
    ).tolist()