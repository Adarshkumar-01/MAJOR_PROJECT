from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from models.concept import Concept
from services.auth_service import get_current_user
from services.progression_service import is_concept_unlocked

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/learn/next")
def get_next_concept(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    concepts = db.query(Concept).order_by(
        Concept.order_index
    ).all()

    for concept in concepts:

        unlocked = is_concept_unlocked(
            db,
            current_user.id,
            concept.id
        )

        if unlocked:
            return {
                "id": concept.id,
                "topic": concept.topic,
                "difficulty": concept.difficulty
            }

    return {
        "message": "All concepts mastered 🎉"
    }