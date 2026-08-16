from unittest import result
import json
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import db
from ..database.db import SessionLocal
from ..schemas.submission_schemas import CodeSubmission
from ..models.practice_problem import PracticeProblem
from ..models import mastery
from ..models.problem_progress import ProblemProgress
from ..models.submission import Submission
from ..models.mastery import Mastery
from ..models.concept import Concept
from ..models.badge import Badge
from ..models.solved_question import SolvedQuestion
from ..services.ai_service import generate_ai_review
from ..services.code_analysis_service import analyze_java_code
from ..services.performance_engine import evaluate_performance
from ..services.algorithm_detection_service import detect_algorithm
from ..services.optimization_service import suggest_optimization
from ..services.hint_generator_service import generate_hint
from ..services.plagiarism_service import detect_plagiarism
from ..services.code_explanation_service import explain_code
from ..services.auth_service import get_current_user
from ..services.java_executor import execute_java_code
from ..services.progression_service import is_concept_unlocked
from ..services.decision_engine_service import decide_next_action
from ..services.submission_pipeline_service import process_submission
from ..services.achievement_service import create_concept_mastered_achievement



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

    # 1️⃣ Validate concept
    concept_obj = db.query(Concept).filter(Concept.id == data.concept_id).first()
    if not concept_obj:
            return {"error": "Invalid concept_id"}
    problem = db.query(PracticeProblem).filter(
    PracticeProblem.id == data.question_id
    ).first()

    if not problem:
        return {
        "error": "Invalid question_id"
        }

    # Check if this question was already solved by this user

    already_solved = db.query(SolvedQuestion).filter(
        SolvedQuestion.user_id == current_user.id,
        SolvedQuestion.question_id == data.question_id
    ).first()


    if not is_concept_unlocked(
        db,
        current_user.id,
        concept_obj.id
):
        return {
            "error": "Concept is locked. Complete previous concept requirements first."
    }

    # 3️⃣ Execute Code

    result = process_submission(
    db=db,
    current_user=current_user,
    data=data
)
    output_text = result["output"]
    error_text = result["error"]
    execution_time = result["execution_time_ms"]
    compile_time = result["compile_time_ms"]
    expected_output = (
    problem.expected_output.strip()
    if problem.expected_output
    else ""
)

    actual_output = (
    output_text.strip()
    if output_text
    else ""
)

    is_correct = (
    error_text == ""
    and actual_output == expected_output
)



    # 5️⃣ Structural Code Analysis
    analysis_result = analyze_java_code(
        code=data.code,
        execution_error=error_text
    )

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
       

# 7️⃣ Increase Attempts

    mastery.attempts += 1

# ---------------------------
# 🔥 UPDATE PROBLEM PROGRESS
# ---------------------------

    progress = db.query(ProblemProgress).filter(
        ProblemProgress.user_id == current_user.id,
        ProblemProgress.concept_id == data.concept_id
    ).first()

# Create if not exists

    if not progress:

        progress = ProblemProgress(
            user_id=current_user.id,
            concept_id=data.concept_id,
            easy_solved=0,
            medium_solved=0,
            hard_solved=0,
            total_attempts=0
        )

        db.add(progress)
        db.commit()
        db.refresh(progress)

# Increase attempts

    progress.total_attempts += 1

# Detect difficulty

    difficulty = getattr(
        data,
        "difficulty",
        "easy"
    ).lower()

# Duplicate completion protection

    already_completed = (

        (
             difficulty == "easy"
            and progress.easy_solved >= 1
        )

        or

        (
            difficulty == "medium"
            and progress.medium_solved >= 1
        )

        or

        (
             difficulty == "hard"
            and progress.hard_solved >= 1
        )
    )

# 8️⃣ Adaptive Scoring

    if (is_correct and not already_completed and not already_solved):

        if mastery.mastery_score < 30:
            mastery.mastery_score += 40

        elif mastery.mastery_score < 70:
            mastery.mastery_score += 25

        else:
            mastery.mastery_score += 10

    else:

        if mastery.mastery_score < 30:
            mastery.mastery_score -= 5

        elif mastery.mastery_score < 70:
            mastery.mastery_score -= 10

        else:
            mastery.mastery_score -= 20

    mastery.mastery_score = max(
        0,
        min(100, mastery.mastery_score)
        )

# Update solved count ONLY if correct

    if is_correct and not already_solved:

    # EASY

        if (
            difficulty == "easy"
            and progress.easy_solved == 0
        ):

            progress.easy_solved = 1

    # MEDIUM

        elif (
            difficulty == "medium"
            and progress.medium_solved == 0
        ):

            progress.medium_solved = 1

    # HARD

        elif (
            difficulty == "hard"
            and progress.hard_solved == 0
        ):

            progress.hard_solved = 1

    if is_correct and not already_solved:

        solved = SolvedQuestion(
        user_id=current_user.id,
        question_id=data.question_id
    )

        db.add(solved)
        db.commit()
    # 9️⃣ Feedback System

    if is_correct:

        feedback = "✅ Correct! Great job."

    elif "error:" in error_text:

        feedback = (
        "⚠ Compilation error. "
        "Check syntax carefully."
    )

    else:

        feedback = (
        "❌ Runtime error. "
        "Check logic and inputs."
    )
    # 🧠 AI Review

    
    # 💡 Hint Generation

    hints = None

    if error_text != "":

        hints = generate_hint(
            code=data.code,
            error=error_text,
            concept=concept_obj.topic,
            mastery_score=mastery.mastery_score
        )
    # 🔟 Recommendation

    practice_completed = (
    progress.easy_solved >= 1
    and progress.medium_solved >= 1
    and progress.hard_solved >= 1
)

    # 🔗 Blockchain Achievement Trigger
    # Only fires once, the moment a concept becomes fully mastered -
    # never on every correct submission.

    blockchain_achievement = None

    if mastery.mastery_score >= 70 and practice_completed:

        record = create_concept_mastered_achievement(
            db=db,
            user_id=current_user.id,
            concept_id=data.concept_id,
            mastery_score=mastery.mastery_score,
        )

        blockchain_achievement = {
            "achievement_type": record.achievement_type,
            "achievement_hash": record.achievement_hash,
            "tx_hash": record.tx_hash,
            "block_number": record.block_number,
            "status": record.status,
        }

    if mastery.mastery_score >= 70 and practice_completed:

        recommendation = (
        "🎉 Concept mastered! "
        "You can move to next concept."
    )

    elif mastery.mastery_score >= 70:

        recommendation = (
        "✅ Good understanding. "
        "Solve more problems to unlock next concept."
    )

    elif mastery.mastery_score >= 40:

        recommendation = (
        "📘 Practice more to improve mastery."
    )

    else:

        recommendation = (
        "🔁 Revise theory and try again."
    )
        # 🔥 Adaptive Decision Engine

    decision = decide_next_action(
    is_correct=is_correct,
    mastery_score=mastery.mastery_score,
    attempts=mastery.attempts,
    practice_completed=practice_completed
)

    # 11️⃣ Store Submission
    submission = Submission(

        user_id=current_user.id,

        concept_id=data.concept_id,

        code_text=data.code,

        output=output_text,

        error_text=error_text,

        score=analysis_result["final_score"],

        execution_time=execution_time,

        ai_review=  None,

        analysis_json=json.dumps(analysis_result),

        optimization_json=None,

        plagiarism_json=None,

        hints_json=json.dumps(hints),

        algorithm_detected=None,

        time_complexity=None,
)

    db.add(submission)
    db.commit()
    db.refresh(submission)

    # 12️⃣ Badge System

    total_submissions = db.query(Submission).filter(
        Submission.user_id == current_user.id
    ).count()

    mastered_count = db.query(Mastery).filter(
        Mastery.user_id == current_user.id,
        Mastery.mastery_score >= 70
    ).count()

    existing_badges = db.query(Badge).filter(
        Badge.user_id == current_user.id
    ).all()

    existing_badge_names = [b.badge_name for b in existing_badges]

    def award_badge(name):

        if name not in existing_badge_names:
            badge = Badge(
                user_id=current_user.id,
                badge_name=name
            )

            db.add(badge)
            db.commit()

    if total_submissions == 1:
        award_badge("First Submission")

    if total_submissions >= 5:
        award_badge("Consistent Learner")

    if mastery.mastery_score >= 70:
        award_badge("Concept Master")

    if mastered_count >= 2:
        award_badge("Fast Learner")

    db.refresh(mastery)

    # 13️⃣ Final Response

    return {

    "submission_id": submission.id,

    "execution": {

        "output": output_text,

        "error": error_text,

        "execution_time_ms": execution_time,

        "compile_time_ms": compile_time
    },

    "learning": {

        "mastery_score": mastery.mastery_score,

        "attempts": mastery.attempts,

        "feedback": feedback,

        "recommendation": recommendation
    },

    "practice_progress": {

        "easy": progress.easy_solved,

        "medium": progress.medium_solved,

        "hard": progress.hard_solved,

        "practice_completed": practice_completed
    },
    "analysis":
    json.loads(
        submission.analysis_json
    )
    if submission.analysis_json
    else None,

"ai_review":
    submission.ai_review,

"optimization":
    json.loads(
        submission.optimization_json
    )
    if submission.optimization_json
    else None,

"plagiarism":
    json.loads(
        submission.plagiarism_json
    )
    if submission.plagiarism_json
    else None,

    "decision": decision,
    "duplicate_submission": already_solved is not None,

    "blockchain_achievement": blockchain_achievement,
}
