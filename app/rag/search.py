from qdrant_client import QdrantClient
from qdrant_client.models import QueryRequest, Filter, FieldCondition, MatchValue
from .vector_db import get_qdrant
from .embeddings import embed

async def code_search(query: str):
    q = get_qdrant()

    vector = embed(query)

    result = q.query_points(
        collection_name="CodeHelper",
        query=vector,
        limit=5
    )

    hits = []
    for point in result.points:
        hits.append({
            "id": point.id,
            "score": point.score,
            "path": point.payload.get("path"),
            "content": point.payload.get("content")
        })

    return hits
