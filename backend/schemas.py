from pydantic import BaseModel

class CodeExplainRequest(BaseModel):
    code: str
    mode: str  # "beginner" or "mentor"

class CodeExplainResponse(BaseModel):
    explanation: str
    language: str
