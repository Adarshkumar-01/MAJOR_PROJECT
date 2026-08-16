from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database.db import SessionLocal
from ..services.leaderboard_service import generate_leaderboard

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/leaderboard")
def get_leaderboard(
    db: Session = Depends(get_db)
):

    leaderboard = generate_leaderboard(db)

    return {
        "leaderboard": leaderboard
    }