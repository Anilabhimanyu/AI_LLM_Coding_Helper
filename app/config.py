from pydantic_settings import BaseSettings
import os
class Settings(BaseSettings):
    LLM_API_KEY: str = f"AIzaS______________________"          # put your Gemini API key here
    LLM_API_URL: str = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={LLM_API_KEY}"
    TIMEOUT: int = 60
    QDRANT_URL: str = "https://79ffa4d5-4c43-444e-8b1e-aaaaaaa.sa-east-1-0.aws.cloud.qdrant.io:6333"
    QDRANT_API_KEY: str = "eyJ_________.eyJh__________.931__-zF4fS_UM7SHo9X__________________"



    class Config:
        env_file = ".env"

settings = Settings()
