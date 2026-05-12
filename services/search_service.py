from sentence_transformers import SentenceTransformer

search_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

def get_embedding(text: str):

    embedding = search_model.encode(text)

    return embedding.tolist()