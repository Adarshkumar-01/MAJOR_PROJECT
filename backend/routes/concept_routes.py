from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database.db import get_db
from models.concept import Concept
from models.user import User
from services.auth_service import get_current_user
from pydantic import BaseModel
from typing import List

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

    class Config:
        from_attributes = True


@router.get("", response_model=List[ConceptListResponse])
async def get_all_concepts(db: Session = Depends(get_db)):
    """
    Get all available concepts.
    
    Returns a list of all programming concepts in the database.
    Authentication not required for this endpoint.
    
    Args:
        db: Database session dependency
        
    Returns:
        List of concept summaries (id, language, topic, difficulty)
    """
    concepts = db.query(Concept).all()
    return concepts


@router.get("/{concept_id}", response_model=ConceptResponse)
async def get_concept(
    concept_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get a specific concept by ID.
    
    Requires authentication. Returns full concept details including
    explanation and example code.
    
    Args:
        concept_id: ID of the concept to retrieve
        db: Database session dependency
        current_user: Currently authenticated user (dependency injection)
        
    Returns:
        Full concept details
        
    Raises:
        HTTPException: If concept not found (404)
    """
    concept = db.query(Concept).filter(Concept.id == concept_id).first()
    
    if not concept:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Concept with id {concept_id} not found"
        )
    
    return concept
