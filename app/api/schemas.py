from pydantic import BaseModel

class CodeRequest(BaseModel):
    code: str
    language: str = "python"

class RefactorRequest(BaseModel):
    code: str
    goal: str = "improve readability and performance"
