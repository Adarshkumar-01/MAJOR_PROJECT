from pydantic import BaseModel

class CodeSubmission(BaseModel):
    concept_id: int
    code: str
    difficulty: str