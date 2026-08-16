from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database.db import SessionLocal
from ..services.auth_service import get_current_user
from ..services.progression_service import is_concept_unlocked

from ..models.mastery import Mastery
from ..models.problem_progress import ProblemProgress
from ..models.concept import Concept

router = APIRouter(
    prefix="/progress",
    tags=["Concept Unlock"]
)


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

    concepts = db.query(Concept).order_by(
        Concept.order_index
    ).all()

    response = []

    for c in concepts:

        mastery = db.query(Mastery).filter(
            Mastery.user_id == current_user.id,
            Mastery.concept_id == c.id
        ).first()

        mastery_score = (
            mastery.mastery_score
            if mastery else 0
        )

        progress = db.query(ProblemProgress).filter(
            ProblemProgress.user_id == current_user.id,
            ProblemProgress.concept_id == c.id
        ).first()

        easy_done = progress.easy_solved if progress else 0
        medium_done = progress.medium_solved if progress else 0
        hard_done = progress.hard_solved if progress else 0

        practice_completed = (
            easy_done >= 2
            or medium_done >= 3
            or hard_done >= 4
        )

        unlocked = is_concept_unlocked(
            db,
            current_user.id,
            c.id
        )

        completed = (
            mastery_score >= 70
            and practice_completed
        )

        response.append({
            "concept_id": c.id,
            "topic": c.topic,

            "mastery_score": mastery_score,

            "practice_progress": {
                "easy": easy_done,
                "medium": medium_done,
                "hard": hard_done
            },

            "practice_completed": practice_completed,

            "completed": completed,

            "locked": not unlocked
        })

    return response