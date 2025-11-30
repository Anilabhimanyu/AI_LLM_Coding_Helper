from pathlib import Path
from .vector_db import get_qdrant

from .embeddings import embed


def index_repo(path: str):
    q = get_qdrant()
    files = []

    for ext in ["*.md"]:
        files.extend(Path(path).rglob(ext))

    points = []
    idx = 1

    for f in files:

        text = f.read_text(encoding="utf-8")
        vector = embed(text)

        points.append({
            "id": idx,
            "vector": vector,
            "payload": {
                "path": str(f),
                "content": text
            }
        })
        idx += 1

    q.upsert(collection_name="CodeHelper", points=points)
    return {"indexed": len(files)}


