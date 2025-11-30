from fastapi import FastAPI
from .api.routes import router as api_router
from .api.rag_routes import rag_router as rag_router
from .rag.vector_db import init_collection

app = FastAPI(title="AI Coding Assistant")

init_collection()
app.include_router(api_router, prefix="/api")
app.include_router(rag_router, prefix="/rag")
