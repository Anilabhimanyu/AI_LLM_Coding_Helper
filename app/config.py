from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    LLM_API_KEY: str = ""          # put your Gemini API key here
    LLM_API_URL: str = ""
    TIMEOUT: int = 60

    class Config:
        env_file = ".env"

settings = Settings()
