from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from services.auth_service import get_current_user
from models.submission import Submission
from models.mastery import Mastery
from models.concept import Concept

router = APIRouter(prefix="/analytics", tags=["Analytics"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/dashboard")
def get_dashboard(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    # 1️⃣ Total submissions
    submissions = db.query(Submission).filter(
        Submission.user_id == current_user.id
    ).all()

    total_submissions = len(submissions)
    correct_submissions = len([s for s in submissions if s.score == 100])

    accuracy = 0
    if total_submissions > 0:
        accuracy = round((correct_submissions / total_submissions) * 100, 2)

    # 2️⃣ Mastery per concept
    masteries = db.query(Mastery).filter(
        Mastery.user_id == current_user.id
    ).all()

    mastery_map = {}
    for m in masteries:
        concept = db.query(Concept).filter(Concept.id == m.concept_id).first()
        mastery_map[concept.topic] = m.mastery_score

    # 3️⃣ Strongest & Weakest Concept
    strongest = None
    weakest = None

    if mastery_map:
        strongest = max(mastery_map, key=mastery_map.get)
        weakest = min(mastery_map, key=mastery_map.get)

    # 4️⃣ Completion %
    all_concepts = db.query(Concept).count()
    mastered_concepts = len([m for m in masteries if m.mastery_score >= 70])

    completion_percentage = 0
    if all_concepts > 0:
        completion_percentage = round((mastered_concepts / all_concepts) * 100, 2)
    # 🧠 Auto Recommendation System

    recommended_concept = None

    if mastery_map:
        weakest_topic = min(mastery_map, key=mastery_map.get)
        weakest_score = mastery_map[weakest_topic]

        if weakest_score < 70:
            recommended_concept = f"Practice more on '{weakest_topic}'"
        else:
            recommended_concept = "Great progress! Try next unlocked concept."

    return {
        "total_submissions": total_submissions,
        "accuracy_percentage": accuracy,
        "completion_percentage": completion_percentage,
        "strongest_concept": strongest,
        "weakest_concept": weakest,
        "mastery_map": mastery_map,
        "recommended_concept": recommended_concept
    }