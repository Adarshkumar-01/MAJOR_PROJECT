from fastapi import APIRouter, Depends, HTTPException
import json
from sqlalchemy.orm import Session
from ..database.db import SessionLocal
from ..services.auth_service import get_current_user
from ..models.concept import Concept
from ..models.mastery import Mastery
from ..services.question_generator_service import generate_question
from ..services.adaptive_difficulty_service import get_difficulty
from ..models.practice_problem import PracticeProblem
router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/practice-question")
def get_practice_question(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    masteries = db.query(Mastery).filter(
        Mastery.user_id == current_user.id
    ).all()

    weak_concept = None
    concept_id = None

    lowest_score = 101

    # Detect weakest concept
    for m in masteries:

        if m.mastery_score < lowest_score:

            concept = db.query(Concept).filter(
                Concept.id == m.concept_id
            ).first()

            if concept:
                weak_concept = concept.topic
                concept_id = concept.id
                lowest_score = m.mastery_score

    # If user is new
    if not weak_concept:

        concept = db.query(Concept).order_by(Concept.order_index).first()

        weak_concept = concept.topic
        concept_id = concept.id
        lowest_score = 0

    # Get mastery for that concept
    mastery = db.query(Mastery).filter(
        Mastery.user_id == current_user.id,
        Mastery.concept_id == concept_id
    ).first()

    mastery_score = mastery.mastery_score if mastery else 0

    # Determine difficulty
    difficulty = get_difficulty(mastery_score)

    # Generate AI question
    # Check existing questions in database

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
    # No cached question found


    if problem:

        return {

        "question_id": problem.id,

        "concept": weak_concept,

        "difficulty": difficulty,

        "question": {

            "question": problem.question,

            "hint": problem.hint,

            "sample_input": problem.sample_input or "",

            "sample_output": problem.sample_output or ""

        }

    }

    generated = generate_question(
        concept=weak_concept,
        difficulty=difficulty
    )

    if isinstance(generated, dict) and generated.get("error"):
        # AI generation failed; fall back to a canned practice problem for local development
        generated = {
            "question": "Write a Java function `sum` that returns the sum of two integers.",
            "hint": "Use simple addition of two integers.",
            "sample_input": "1 2",
            "sample_output": "3",
            "expected_output": "3",
            "hidden_test_cases": [
                {"input": "5 7", "output": "12"},
                {"input": "-1 4", "output": "3"}
            ],
            "_fallback": True
        }
    # Normalize generated fields to safe defaults
    q_text = generated.get("question", "")
    q_hint = generated.get("hint", "")
    q_sample_input = generated.get("sample_input", "") or ""
    q_sample_output = generated.get("sample_output", "") or ""
    q_expected_output = generated.get("expected_output", "") or ""
    q_hidden = generated.get("hidden_test_cases", [])

    try:
        hidden_json = json.dumps(q_hidden)
    except Exception:
        hidden_json = json.dumps([])

    new_problem = PracticeProblem(
        concept_id=concept_id,
        difficulty=difficulty,
        question=q_text,
        hint=q_hint,
        sample_input=q_sample_input,
        sample_output=q_sample_output,
        expected_output=q_expected_output,
        hidden_test_cases=hidden_json,
        source="ai"
    )
    db.add(new_problem)

    db.commit()

    db.refresh(new_problem)

    return {
        "question_id": new_problem.id,
        "concept": weak_concept,
        "difficulty": difficulty,
        "question": generated
    }