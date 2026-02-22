from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from schemas.submission_schemas import CodeSubmission
from services.auth_service import get_current_user
from services.java_executor import execute_java_code
from models.submission import Submission
from models.mastery import Mastery
from models.concept import Concept

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/submit-code")
def submit_code(
    data: CodeSubmission,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    # 1️⃣ Validate concept exists
    concept_obj = db.query(Concept).filter(Concept.id == data.concept_id).first()
    if not concept_obj:
        return {"error": "Invalid concept_id"}

    # 🔐 LOCK CHECK (CORRECTED)

    concepts = db.query(Concept).order_by(Concept.order_index).all()
    unlock_next = True

    for c in concepts:

        mastery_record = db.query(Mastery).filter(
            Mastery.user_id == current_user.id,
            Mastery.concept_id == c.id
        ).first()

        mastery_score = mastery_record.mastery_score if mastery_record else 0

        # If this is the concept being submitted
        if c.id == concept_obj.id:
            if not unlock_next:
                return {"error": "Concept is locked. Complete previous concept first."}
            break

        # Decide unlock state for next concept
        if mastery_score >= 70:
            unlock_next = True
        else:
            unlock_next = False

    # 2️⃣ Execute Java code
    result = execute_java_code(data.code)

    # 3️⃣ Fetch existing mastery
    mastery = db.query(Mastery).filter(
        Mastery.user_id == current_user.id,
        Mastery.concept_id == data.concept_id
    ).first()

    # 4️⃣ If mastery doesn't exist, create it
    if not mastery:
        mastery = Mastery(
            user_id=current_user.id,
            concept_id=data.concept_id,
            mastery_score=0,
            attempts=0
        )
        db.add(mastery)
        db.commit()
        db.refresh(mastery)

    # 5️⃣ Increase attempts
    mastery.attempts += 1

    # 6️⃣ Adaptive scoring
    if result["error"] == "":
        mastery.mastery_score += 30
    else:
        mastery.mastery_score -= 10

    # 7️⃣ Clamp between 0 and 100
    mastery.mastery_score = max(0, min(100, mastery.mastery_score))

    # 8️⃣ Store submission
    submission = Submission(
        user_id=current_user.id,
        concept_id=data.concept_id,
        code_text=data.code,
        output=result["output"],
        error_text=result["error"],
        score=100 if result["error"] == "" else 0,
        execution_time=0.0
    )

    db.add(submission)
    db.commit()
    db.refresh(mastery)

    # 9️⃣ Return adaptive response
    return {
        "output": result["output"],
        "error": result["error"],
        "mastery_score": mastery.mastery_score,
        "attempts": mastery.attempts
    }