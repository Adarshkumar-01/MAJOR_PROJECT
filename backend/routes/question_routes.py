from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from services.auth_service import get_current_user
from models.concept import Concept
from models.mastery import Mastery
from services.question_generator_service import generate_question
from services.adaptive_difficulty_service import get_difficulty
from models.practice_problem import PracticeProblem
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

            "sample_input": problem.sample_input,

            "sample_output": problem.sample_output

        }

    }

    generated = generate_question(

        concept=weak_concept,

        difficulty=difficulty

)
    new_problem = PracticeProblem(

    concept_id=concept_id,

    difficulty=difficulty,

    question=generated["question"],

    hint=generated["hint"],

    sample_input=generated["sample_input"],

    sample_output=generated["sample_output"],

    expected_output=generated["expected_output"],

    hidden_test_cases=str(
        generated["hidden_test_cases"]
    ),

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