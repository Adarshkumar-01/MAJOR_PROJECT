from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database.db import get_db
from models.concept import Concept
from models.user import User
from services.auth_service import get_current_user
from pydantic import BaseModel
from typing import List
from services.progression_service import is_concept_unlocked

router = APIRouter(prefix="/concepts", tags=["concepts"])


# Pydantic schemas for concept responses
class ConceptResponse(BaseModel):
    """Schema for concept response."""

    id: int
    language: str
    topic: str
    explanation: str
    example_code: str
    difficulty: str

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

    return concept