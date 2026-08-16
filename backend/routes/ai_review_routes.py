import json

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database.db import SessionLocal

from ..services.auth_service import get_current_user

from ..models.submission import Submission

router = APIRouter(
    prefix="/ai-review",
    tags=["AI Review"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/{submission_id}")
def get_ai_review(
    submission_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    submission = db.query(Submission).filter(
        Submission.id == submission_id,
        Submission.user_id == current_user.id
    ).first()

    if not submission:
        return {
            "error": "Submission not found"
        }

    return {

        "ai_review": submission.ai_review,

        "hints": json.loads(
            submission.hints_json
        ) if submission.hints_json else None
    }