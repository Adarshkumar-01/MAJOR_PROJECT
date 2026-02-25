from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from services.auth_service import get_current_user
from services.adaptive_service import generate_adaptive_problem
from models.mastery import Mastery
from models.concept import Concept

router = APIRouter(prefix="/adaptive", tags=["Adaptive System"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/next-problem/{concept_id}")
def get_next_problem(
    concept_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    concept = db.query(Concept).filter(Concept.id == concept_id).first()

    if not concept:
        return {"error": "Invalid concept_id"}

    mastery = db.query(Mastery).filter(
        Mastery.user_id == current_user.id,
        Mastery.concept_id == concept_id
    ).first()

    mastery_score = mastery.mastery_score if mastery else 0

    adaptive_problem = generate_adaptive_problem(
        concept=concept.topic,
        mastery_score=mastery_score
    )

    return {
        "concept": concept.topic,
        "mastery_score": mastery_score,
        "adaptive_problem": adaptive_problem
    }