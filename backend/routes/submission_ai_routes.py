import json

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database.db import SessionLocal
from ..models.submission import Submission
from ..models.concept import Concept

from ..services.auth_service import get_current_user
from ..services.ai_service import generate_ai_review


router = APIRouter(
    prefix="/submission",
    tags=["Submission AI"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/{submission_id}/review")
def generate_review(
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

    # Return cached review if already generated
    if submission.ai_review:

        return {
            "status": "cached",
            "ai_review": submission.ai_review
        }

    concept = db.query(Concept).filter(
        Concept.id == submission.concept_id
    ).first()

    if not concept:
        return {
            "error": "Concept not found"
        }

    # Generate AI review
    review = generate_ai_review(
        code=submission.code_text,
        error=submission.error_text or "",
        concept=concept.topic
    )

    submission.ai_review = review

    db.commit()
    db.refresh(submission)

    return {
        "status": "generated",
        "ai_review": submission.ai_review
    }