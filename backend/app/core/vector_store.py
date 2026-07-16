import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.http import models

load_dotenv()

QDRANT_URL = os.environ.get("QDRANT_URL", "http://localhost:6333")
COLLECTION_NAME = "proposals_collection"

def get_qdrant_client() -> QdrantClient:
    return QdrantClient(url=QDRANT_URL)

def init_vector_store():
    client = get_qdrant_client()
    collections_response = client.get_collections()
    
    collection_exists = any(
        collection.name == COLLECTION_NAME 
        for collection in collections_response.collections
    )

    if not collection_exists:
        print(f"Collection '{COLLECTION_NAME}' not found. Creating...")
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(
                size=1024,  # BAAI/bge-large-en-v1.5 embeddings size
                distance=models.Distance.COSINE
            )
        )
        print(f"Collection '{COLLECTION_NAME}' created successfully.")
    else:
        print(f"Collection '{COLLECTION_NAME}' already exists.")

if __name__ == "__main__":
    init_vector_store()
