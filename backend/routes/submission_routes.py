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

    # 2️⃣ LOCK CHECK (Adaptive Unlock Logic)

    concepts = db.query(Concept).order_by(Concept.order_index).all()
    unlock_next = True

    for c in concepts:

        mastery_record = db.query(Mastery).filter(
            Mastery.user_id == current_user.id,
            Mastery.concept_id == c.id
        ).first()

        mastery_score = mastery_record.mastery_score if mastery_record else 0

        if c.id == concept_obj.id:
            if not unlock_next:
                return {
                    "error": "Concept is locked. Complete previous concept with 70% mastery first."
                }
            break

        if mastery_score >= 70:
            unlock_next = True
        else:
            unlock_next = False

    # 3️⃣ Execute Java Code
    result = execute_java_code(data.code)

    error_text = result["error"] if result["error"] else ""
    output_text = result["output"] if result["output"] else ""

    # 4️⃣ Fetch or Create Mastery Record
    mastery = db.query(Mastery).filter(
        Mastery.user_id == current_user.id,
        Mastery.concept_id == data.concept_id
    ).first()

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

    # 5️⃣ Increase Attempts
    mastery.attempts += 1

    # 6️⃣ Adaptive Scoring Logic
    if error_text == "":
        mastery.mastery_score += 30
    else:
        mastery.mastery_score -= 10

    # Clamp between 0 and 100
    mastery.mastery_score = max(0, min(100, mastery.mastery_score))

    # 7️⃣ Smart Feedback System

    if error_text == "":
        feedback = "✅ Correct! Great job."
    elif "error:" in error_text:
        feedback = "⚠ Compilation error. Check syntax carefully."
    else:
        feedback = "❌ Runtime error. Check logic and inputs."

    # 8️⃣ Recommendation System

    if mastery.mastery_score >= 70:
        recommendation = "🎉 Concept mastered! You can move to next concept."
    elif mastery.mastery_score >= 40:
        recommendation = "📘 Practice more to improve mastery."
    else:
        recommendation = "🔁 Revise theory and try again."

    # 9️⃣ Store Submission
    submission = Submission(
        user_id=current_user.id,
        concept_id=data.concept_id,
        code_text=data.code,
        output=output_text,
        error_text=error_text,
        score=100 if error_text == "" else 0,
        execution_time=0.0
    )

    db.add(submission)
    db.commit()
    db.refresh(mastery)

    # 🔟 Return Adaptive Response
    return {
        "output": output_text,
        "error": error_text,
        "mastery_score": mastery.mastery_score,
        "attempts": mastery.attempts,
        "feedback": feedback,
        "recommendation": recommendation
    }