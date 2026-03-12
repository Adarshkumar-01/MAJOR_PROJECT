from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.db import SessionLocal
from services.auth_service import get_current_user
from models.mastery import Mastery
from models.concept import Concept

from services.question_generator_service import generate_question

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

    # Detect weakest concept
    lowest_score = 101

    for m in masteries:

        if m.mastery_score < lowest_score:

            concept = db.query(Concept).filter(
                Concept.id == m.concept_id
            ).first()

            weak_concept = concept.topic
            lowest_score = m.mastery_score

    # If no progress yet
    if not weak_concept:
        weak_concept = "Variables"

    question = generate_question(weak_concept)

    return {
        "concept": weak_concept,
        "practice_question": question
    }