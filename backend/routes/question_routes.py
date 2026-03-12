from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from services.auth_service import get_current_user
from models.concept import Concept
from models.mastery import Mastery
from services.question_generator_service import generate_question
from services.adaptive_difficulty_service import get_difficulty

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
    question = generate_question(
        concept=weak_concept,
        difficulty=difficulty
    )

    return {
        "concept": weak_concept,
        "difficulty": difficulty,
        "question": question
    }