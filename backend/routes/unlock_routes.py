from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from services.auth_service import get_current_user
from models.mastery import Mastery
from models.concept import Concept

router = APIRouter(prefix="/concepts", tags=["Concept Unlock"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/unlock-status")
def get_unlock_status(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    concepts = db.query(Concept).order_by(Concept.order_index).all()

    unlock_next = True
    response = []

    for c in concepts:

        mastery = db.query(Mastery).filter(
            Mastery.user_id == current_user.id,
            Mastery.concept_id == c.id
        ).first()

        mastery_score = mastery.mastery_score if mastery else 0

        response.append({
            "concept_id": c.id,
            "topic": c.topic,
            "mastery_score": mastery_score,
            "locked": not unlock_next
        })

        if mastery_score >= 70:
            unlock_next = True
        else:
            unlock_next = False

    return response