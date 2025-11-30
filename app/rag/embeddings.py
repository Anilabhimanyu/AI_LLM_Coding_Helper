import google.generativeai as genai
import os
from app.config import settings

genai.configure(api_key=os.getenv("LLM_API_KEY"))


def embed(text: str) -> list:
    genai.configure(api_key=settings.LLM_API_KEY)
    resp = genai.embed_content(
        model="text-embedding-004",
        content=text
    )
    return resp["embedding"]


