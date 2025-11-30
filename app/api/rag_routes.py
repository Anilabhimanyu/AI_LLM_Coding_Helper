# ==============================
# FILE: app/api/rag_routes.py
# ==============================
from fastapi import APIRouter
from pydantic import BaseModel
from app.rag.indexer import index_repo
from app.rag.search import code_search, get_qdrant
from app.services.llm_client import LLMClient

rag_router = APIRouter() #prefix="/rag", tags=["RAG"]


class IndexReq(BaseModel):
    path: str


class QueryReq(BaseModel):
    prompt: str


@rag_router.post("/index")
async def index(req: IndexReq):
    return index_repo(req.path)



@rag_router.post("/query")
async def query(req: QueryReq):
    context = await code_search(req.prompt)
    merged = "\n\n".join([c["content"] for c in context])

    prompt = f"""
                Use this code context:
                {merged}
                
                User question:
                {req.prompt}
            """

    llm = LLMClient()
    answer = await llm.generate(prompt)

    return {
        "answer": answer,
        "context_used": len(context)
    }

@rag_router.get("/list-collections")
def list_collections():
    q = get_qdrant()
    return q.get_collections()