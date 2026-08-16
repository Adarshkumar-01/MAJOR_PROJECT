from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database.db import SessionLocal
from ..services.auth_service import get_current_user
from ..models.badge import Badge

router = APIRouter(prefix="/badges", tags=["Badges"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def get_user_badges(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    badges = db.query(Badge).filter(
        Badge.user_id == current_user.id
    ).all()

    return [{"badge": b.badge_name} for b in badges]