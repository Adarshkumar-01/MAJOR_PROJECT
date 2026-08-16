from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import json

from ..database.db import SessionLocal
from ..models.submission import Submission

from ..services.auth_service import get_current_user
from ..services.plagiarism_service import detect_plagiarism


router = APIRouter(
    prefix="/submission",
    tags=["Submission Plagiarism"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/{submission_id}/plagiarism")
def generate_plagiarism(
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

    # Return cached result
    if submission.plagiarism_json:

        try:
            plagiarism = json.loads(
                submission.plagiarism_json
            )
        except Exception:
            plagiarism = submission.plagiarism_json

        return {
            "status": "cached",
            "plagiarism": plagiarism
        }

    # Generate plagiarism result
    plagiarism = detect_plagiarism(
        db,
        current_user.id,
        submission.code_text
    )

    submission.plagiarism_json = json.dumps(
        plagiarism
    )

    db.commit()

    return {
        "status": "generated",
        "plagiarism": plagiarism
    }