from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database.db import SessionLocal
from ..services.auth_service import get_current_user
from ..services.learning_analytics_service import generate_learning_analytics

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/learning-analytics")
def get_learning_analytics(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    analytics = generate_learning_analytics(
        db,
        current_user.id
    )

    return analytics