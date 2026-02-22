from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from models import Concept, Mastery
from services.auth_service import get_current_user

router = APIRouter()

@router.get("/progress")
def get_progress(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):

    concepts = db.query(Concept).order_by(Concept.order_index).all()

    progress_data = []
    unlocked = True  # first concept unlocked by default

    for concept in concepts:
        mastery = db.query(Mastery).filter(
            Mastery.user_id == current_user.id,
            Mastery.concept_id == concept.id
        ).first()

        mastery_score = mastery.mastery_score if mastery else 0
        attempts = mastery.attempts if mastery else 0

        status = "Locked"

        if unlocked:
            status = "Unlocked"

        if mastery_score >= 70:
            status = "Completed"
            unlocked = True
        elif unlocked:
            unlocked = False

        progress_data.append({
            "id": concept.id,
            "topic": concept.topic,
            "mastery_score": mastery_score,
            "attempts": attempts,
            "status": status
        })

    return {"progress": progress_data}