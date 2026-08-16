from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database.db import SessionLocal
from ..services.auth_service import get_current_user
from ..services.learning_path_service import generate_learning_path

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/learning-path")
def get_learning_path(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    path = generate_learning_path(db, current_user.id)

    return {
        "recommended_learning_path": path
    }