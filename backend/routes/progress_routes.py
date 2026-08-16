from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database.db import get_db
from ..models import Concept, Mastery
from ..models.problem_progress import ProblemProgress
from ..services.auth_service import get_current_user
from ..services.progression_service import is_concept_unlocked

router = APIRouter()


@router.get("/progress")
def get_progress(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    concepts = db.query(Concept).order_by(
        Concept.order_index
    ).all()

    progress_data = []

    for concept in concepts:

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

        progress = db.query(ProblemProgress).filter(
            ProblemProgress.user_id == current_user.id,
            ProblemProgress.concept_id == concept.id
        ).first()

        easy_done = progress.easy_solved if progress else 0
        medium_done = progress.medium_solved if progress else 0
        hard_done = progress.hard_solved if progress else 0

        practice_completed = (
            easy_done >= 1
            and medium_done >= 1
            and hard_done >= 1
        )

        unlocked = is_concept_unlocked(
            db,
            current_user.id,
            concept.id
        )

        if mastery_score >= 70 and practice_completed:
            status = "Completed"

        elif unlocked:
            status = "Unlocked"

        else:
            status = "Locked"

        progress_data.append({
            "id": concept.id,
            "topic": concept.topic,
            "mastery_score": mastery_score,
            "attempts": attempts,
            "status": status,
            "practice_progress": {
                "easy": easy_done,
                "medium": medium_done,
                "hard": hard_done
            }
        })

    return {
        "progress": progress_data
    }