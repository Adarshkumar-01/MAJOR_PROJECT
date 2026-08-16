from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database.db import SessionLocal
from ..models.submission import Submission
from ..models.concept import Concept

from ..services.auth_service import get_current_user
from ..services.performance_engine import evaluate_performance
from ..services.algorithm_detection_service import detect_algorithm


router = APIRouter(
    prefix="/submission",
    tags=["Submission Analysis"]
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/{submission_id}/analysis")
def generate_analysis(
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

    # Return cached analysis
    if (
        submission.time_complexity
        and submission.algorithm_detected
    ):

        return {
            "status": "cached",

            "analysis": {
                "time_complexity":
                    submission.time_complexity,

                "algorithm":
                    submission.algorithm_detected
            }
        }

    # Generate analysis
    complexity = evaluate_performance(
        submission.code_text
    )

    algorithm = detect_algorithm(
        submission.code_text
    )

    submission.time_complexity = complexity

    submission.algorithm_detected = algorithm

    db.commit()

    return {
        "status": "generated",

        "analysis": {
            "time_complexity": complexity,

            "algorithm": algorithm
        }
    }