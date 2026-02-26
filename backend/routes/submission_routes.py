from unittest import result
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import SessionLocal
from schemas.submission_schemas import CodeSubmission
from services.auth_service import get_current_user
from services.java_executor import execute_java_code
from models.submission import Submission
from models.mastery import Mastery
from models.concept import Concept
from models.badge import Badge
# from services.ai_service import generate_ai_review
# from services.code_analysis_service import analyze_java_code
# from services.performance_engine import evaluate_performance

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

    result = execute_java_code(data.code)

    output_text = result["output"]
    error_text = result["error"]
    execution_time = result["execution_time_ms"]
    compile_time = result["compile_time_ms"]

    # 🧠 Code Structural Analysis
    analysis_result = analyze_java_code(
        code=data.code,
        execution_error=error_text
    )
    performance_result = evaluate_performance(data.code)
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
    # 🧠 Intelligent Adaptive Scoring

    if error_text == "":

        if mastery.mastery_score < 30:
            mastery.mastery_score += 40   # reward beginners more

        elif mastery.mastery_score < 70:
            mastery.mastery_score += 25   # moderate reward

        else:
            mastery.mastery_score += 10   # harder to improve at high level

    else:

        if mastery.mastery_score < 30:
            mastery.mastery_score -= 5    # beginners not punished harshly

        elif mastery.mastery_score < 70:
            mastery.mastery_score -= 10

        else:
            mastery.mastery_score -= 20   # high level must be precise

    # Clamp between 0 and 100
    mastery.mastery_score = max(0, min(100, mastery.mastery_score))

    # 7️⃣ Smart Feedback System

    if error_text == "":
        feedback = "✅ Correct! Great job."
    elif "error:" in error_text:
        feedback = "⚠ Compilation error. Check syntax carefully."
    else:
        feedback = "❌ Runtime error. Check logic and inputs."
    # 🧠 AI Code Review (Always Triggered)

    ai_feedback = generate_ai_review(
        code=data.code,
        error=error_text,
        concept=concept_obj.topic
    )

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
        score=analysis_result["final_score"],
        execution_time=execution_time
    )

    db.add(submission)
    db.commit()
    # 🏆 Badge System

    # Total submissions
    total_submissions = db.query(Submission).filter(
        Submission.user_id == current_user.id
    ).count()

# Mastered concepts
    mastered_count = db.query(Mastery).filter(
        Mastery.user_id == current_user.id,
        Mastery.mastery_score >= 70
    ).count()

# Check existing badges
    existing_badges = db.query(Badge).filter(
        Badge.user_id == current_user.id
    ).all()

    existing_badge_names = [b.badge_name for b in existing_badges]


    def award_badge(name):
        if name not in existing_badge_names:
            badge = Badge(user_id=current_user.id, badge_name=name)
            db.add(badge)
            db.commit()


# First submission badge
    if total_submissions == 1:
        award_badge("First Submission")

# Consistent learner
    if total_submissions >= 5:
        award_badge("Consistent Learner")

# Concept master
    if mastery.mastery_score >= 70:
        award_badge("Concept Master")

# Fast learner
    if mastered_count >= 2:
        award_badge("Fast Learner")
        db.refresh(mastery)

    # 🔟 Return Adaptive Response
    return {
        "output": output_text,
        "error": error_text,
        "mastery_score": mastery.mastery_score,
        "attempts": mastery.attempts,
        "feedback": feedback,
        "recommendation": recommendation,
        # "ai_review": ai_feedback,
        # "analysis": analysis_result,
        # "execution_time_ms": execution_time,
        # "compile_time_ms": compile_time,
        # "time_complexity": performance_result,
    }