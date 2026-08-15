from pydantic import BaseModel

class CodeSubmission(BaseModel):
    question_id: int
    concept_id: int
    code: str
    difficulty: str