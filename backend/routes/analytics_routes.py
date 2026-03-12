from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from services.auth_service import get_current_user
from models.mastery import Mastery
from models.concept import Concept

from services.learning_analytics_service import analyze_learning_progress

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/learning-analytics")
def learning_analytics(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    masteries = db.query(Mastery).filter(
        Mastery.user_id == current_user.id
    ).all()

    concepts = db.query(Concept).all()

    analytics = analyze_learning_progress(masteries, concepts)

    return analytics