import json

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database.db import SessionLocal
from ..models.submission import Submission

from ..services.auth_service import get_current_user
from ..services.optimization_service import suggest_optimization


router = APIRouter(
    prefix="/submission",
    tags=["Submission Optimization"]
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/{submission_id}/optimization")
def generate_optimization(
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

    # Return cached optimization
    if submission.optimization_json:

        try:
            optimization = json.loads(
                submission.optimization_json
            )
        except Exception:
            optimization = submission.optimization_json

        return {
            "status": "cached",
            "optimization": optimization
        }

    algorithm = (
        submission.algorithm_detected
        or "Unknown"
    )

    complexity = (
        submission.time_complexity
        or "Unknown"
    )

    optimization = suggest_optimization(
        algorithm,
        complexity
    )

    submission.optimization_json = json.dumps(
        optimization
    )

    db.commit()

    return {
        "status": "generated",
        "optimization": optimization
    }