from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import SessionLocal

from services.auth_service import get_current_user
from services.adaptive_service import generate_adaptive_problem
from services.progression_service import is_concept_unlocked

from models.mastery import Mastery
from models.problem_progress import ProblemProgress
from models.concept import Concept

router = APIRouter(
    prefix="/adaptive",
    tags=["Adaptive System"]
)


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

    # ✅ Validate concept
    concept = db.query(Concept).filter(
        Concept.id == concept_id
    ).first()

    if not concept:
        return {
            "error": "Invalid concept_id"
        }

    # ✅ Centralized unlock check
    unlocked = is_concept_unlocked(
        db,
        current_user.id,
        concept.id
    )

    if not unlocked:
        return {
            "error": "Concept is locked"
        }

    # ✅ Mastery
    mastery = db.query(Mastery).filter(
        Mastery.user_id == current_user.id,
        Mastery.concept_id == concept_id
    ).first()

    mastery_score = (
        mastery.mastery_score
        if mastery else 0
    )

    # ✅ Practice Progress
    progress = db.query(ProblemProgress).filter(
        ProblemProgress.user_id == current_user.id,
        ProblemProgress.concept_id == concept_id
    ).first()

    easy_done = progress.easy_solved if progress else 0
    medium_done = progress.medium_solved if progress else 0
    hard_done = progress.hard_solved if progress else 0

    # ✅ Adaptive Difficulty Engine

    if easy_done < 2:
        difficulty = "easy"

    elif medium_done < 3:
        difficulty = "medium"

    elif hard_done < 4:
        difficulty = "hard"

    else:
        difficulty = "completed"

    # ✅ All practice completed
    if difficulty == "completed":

        return {
            "message": "All required problems solved for this concept.",
            "next_step": "Move to next concept"
        }

    # ✅ Generate adaptive problem
    adaptive_problem = generate_adaptive_problem(
        concept=concept.topic,
        mastery_score=mastery_score,
        difficulty=difficulty
    )

    return {

        "concept": concept.topic,

        "mastery_score": mastery_score,

        "difficulty": difficulty,

        "practice_progress": {
            "easy": easy_done,
            "medium": medium_done,
            "hard": hard_done
        },

        "adaptive_problem": adaptive_problem
    }