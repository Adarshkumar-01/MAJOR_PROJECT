from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from models.concept import Concept
from models.mastery import Mastery
from services.auth_service import get_current_user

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
    current_user = Depends(get_current_user)
):
    concepts = db.query(Concept).order_by(Concept.order_index).all()

    for concept in concepts:
        mastery = db.query(Mastery).filter(
            Mastery.user_id == current_user.id,
            Mastery.concept_id == concept.id
        ).first()

        if not mastery or mastery.mastery_score < 70:
            return concept

    return {"message": "All concepts mastered 🎉"}
