from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..models import concept
from ..models.mastery import Mastery
from ..database.db import get_db
from ..models.concept import Concept
from ..models.user import User
from ..services.auth_service import get_current_user
from pydantic import BaseModel
from typing import List
from ..services.progression_service import is_concept_unlocked
from ..services.adaptive_content_service import generate_adaptive_content

router = APIRouter(prefix="/concepts", tags=["concepts"])


# Pydantic schemas for concept responses
class ConceptResponse(BaseModel):
    """
    Schema for detailed concept response.
    """

    id: int

    language: str

    topic: str

    difficulty: str

    explanation: str | None = None

    detailed_explanation: str | None = None

    syntax_explanation: str | None = None

    theory_examples: str | None = None

    key_points: str | None = None

    common_mistakes: str | None = None

    quiz_questions: str | None = None

    example_code: str | None = None

    adaptive_learning: dict | None = None

    class Config:

        from_attributes = True


class ConceptListResponse(BaseModel):
    """Schema for concept list response."""

    id: int
    language: str
    topic: str
    difficulty: str
    locked: bool

    class Config:
        from_attributes = True


@router.get("", response_model=List[ConceptListResponse])
async def get_all_concepts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get all available concepts with lock status.
    """

    concepts = db.query(Concept).all()

    result = []

    for concept in concepts:

        unlocked = is_concept_unlocked(
            db,
            current_user.id,
            concept.id
        )

        result.append({
            "id": concept.id,
            "language": concept.language,
            "topic": concept.topic,
            "difficulty": concept.difficulty,
            "locked": not unlocked
        })

    return result


@router.get("/{concept_id}", response_model=ConceptResponse)
async def get_concept(
    concept_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get a specific concept by ID.
    """

    concept = db.query(Concept).filter(
        Concept.id == concept_id
    ).first()

    if not concept:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Concept with id {concept_id} not found"
        )

    unlocked = is_concept_unlocked(
        db,
        current_user.id,
        concept.id
    )

    if not unlocked:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Concept is locked"
        )

    mastery = db.query(Mastery).filter(
        Mastery.user_id == current_user.id,
        Mastery.concept_id == concept.id
    ).first()

    mastery_score = (
        mastery.mastery_score
        if mastery else 0
)

    attempts = (
        mastery.attempts
        if mastery else 0
)

    adaptive_content = generate_adaptive_content(
        topic=concept.topic,
        mastery_score=mastery_score,
        attempts=attempts
)

    return {

    "id": concept.id,

    "language": concept.language,

    "topic": concept.topic,

    "difficulty": concept.difficulty,

    "explanation": concept.explanation,

    "detailed_explanation":
        concept.detailed_explanation,

    "syntax_explanation":
        concept.syntax_explanation,

    "theory_examples":
        concept.theory_examples,

    "key_points":
        concept.key_points,

    "common_mistakes":
        concept.common_mistakes,

    "quiz_questions":
        concept.quiz_questions,

    "example_code":
        concept.example_code,

    "adaptive_learning":
        adaptive_content

}