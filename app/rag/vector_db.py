
import app.config
from .embeddings import embed
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance

def get_qdrant():
    return QdrantClient(
    url=app.config.settings.QDRANT_URL,
    api_key=app.config.settings.QDRANT_API_KEY,)

def init_collection():
    q = get_qdrant()
    try:
        q.create_collection(
            collection_name="CodeHelper",
            vectors_config=VectorParams(size=768, distance=Distance.COSINE)
        )
    except:
        pass  # already exists