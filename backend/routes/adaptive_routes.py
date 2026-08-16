from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import db
from ..models import concept
from ..database.db import SessionLocal

from ..services.auth_service import get_current_user
from ..services.adaptive_service import generate_adaptive_problem
from ..services.progression_service import is_concept_unlocked
from ..models.practice_problem import PracticeProblem
from ..services.question_generator_service import generate_question

from ..models.mastery import Mastery
from ..models.problem_progress import ProblemProgress
from ..models.concept import Concept
from ..models.problem_progress import ProblemProgress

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
    same_level: bool = False,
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

    # ✅ Practice Progress    # ✅ Practice Progress

    progress = db.query(
        ProblemProgress
    ).filter(

    ProblemProgress.user_id
    == current_user.id,

    ProblemProgress.concept_id
    == concept_id

    ).first()

# Create progress if missing

    if not progress:

        progress = ProblemProgress(

        user_id=current_user.id,

        concept_id=concept_id,

        easy_solved=0,

        medium_solved=0,

        hard_solved=0,

        total_attempts=0
    )

    db.add(progress)

    db.commit()

    db.refresh(progress)

    easy_done = progress.easy_solved
    medium_done = progress.medium_solved
    hard_done = progress.hard_solved

# ✅ Adaptive Difficulty Flow

    if easy_done < 1:

        difficulty = "easy"

    elif medium_done < 1:

        difficulty = "medium"

    elif hard_done < 1:

        difficulty = "hard"

    else:

        difficulty = "completed"

    current_difficulty = difficulty

    # Keep same difficulty if requested

    if same_level:

        difficulty = current_difficulty

# ✅ All practice completed

    if difficulty == "completed":

        return {

        "completed": True,

        "message":

        "🎉 Concept completed successfully.",

        "next_step":

        "Move to next concept"
    }

# ✅ Generate adaptive problem

    problem = (
        db.query(PracticeProblem)
        .filter(
        PracticeProblem.concept_id == concept_id,
        PracticeProblem.difficulty == difficulty,
        PracticeProblem.is_active == True
    )
        .order_by(PracticeProblem.id)
        .first()
)

    if not problem:

        generated = generate_question(
        concept=concept.topic,
        difficulty=difficulty
    )

        if "error" in generated:
            return {
                "error": generated["error"],
                "detail": generated.get(
                    "detail",
                    generated.get("raw_response", "")
                )
            }

        problem = PracticeProblem(
        concept_id=concept_id,
        difficulty=difficulty,
        question=generated["question"],
        hint=generated["hint"],
        sample_input=generated["sample_input"],
        sample_output=generated["sample_output"],
        expected_output=generated["expected_output"],
        hidden_test_cases=str(generated["hidden_test_cases"]),
        source="ai"
    )

        db.add(problem)
        db.commit()
        db.refresh(problem)

    adaptive_problem = {

    "title": problem.question,

    "description": problem.question,

    "hint": problem.hint,

    "starter_code": "",

    "constraints": [],

    "expected_output": problem.expected_output,

    "sample_input": problem.sample_input,

    "sample_output": problem.sample_output,

    "difficulty": difficulty
}
    return {

    "question_id": problem.id,

    "concept": concept.topic,

    "mastery_score": mastery_score,

    "difficulty": difficulty,

    "practice_progress": {

        "easy": easy_done,

        "medium": medium_done,

        "hard": hard_done
    },

      **adaptive_problem
}