import json

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database.db import SessionLocal

from ..services.auth_service import get_current_user

from ..models.submission import Submission

router = APIRouter(
    prefix="/analysis",
    tags=["Analysis"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/{submission_id}")
def get_analysis(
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

        "analysis": json.loads(
            submission.analysis_json
        ),

        "optimization": json.loads(
            submission.optimization_json
        ),

        "algorithm_detected": submission.algorithm_detected,

        "time_complexity": submission.time_complexity
    }