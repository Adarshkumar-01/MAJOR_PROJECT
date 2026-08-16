from ..models.mastery import Mastery
from ..models.submission import Submission
from ..models.concept import Concept


def generate_learning_analytics(db, user_id):

    masteries = db.query(Mastery).filter(
        Mastery.user_id == user_id
    ).all()

    submissions = db.query(Submission).filter(
        Submission.user_id == user_id
    ).all()

    total_attempts = len(submissions)

    if total_attempts == 0:
        return {
            "learning_speed": "Unknown",
            "trend": "No data",
            "predicted_next_mastery": 0,
            "struggling_concepts": []
        }

    total_score = 0
    struggling_concepts = []

    for m in masteries:

        total_score += m.mastery_score

        if m.mastery_score < 40:

            concept = db.query(Concept).filter(
                Concept.id == m.concept_id
            ).first()

            struggling_concepts.append(concept.topic)

    average_mastery = total_score / len(masteries) if masteries else 0

    # Learning speed estimation
    if total_attempts < 10:
        learning_speed = "Slow"
    elif total_attempts < 30:
        learning_speed = "Moderate"
    else:
        learning_speed = "Fast"

    # Trend detection
    if average_mastery > 70:
        trend = "Strong performance"
    elif average_mastery > 40:
        trend = "Improving"
    else:
        trend = "Needs improvement"

    predicted_next_mastery = min(100, round(average_mastery + 10))

    return {
        "learning_speed": learning_speed,
        "trend": trend,
        "predicted_next_mastery": predicted_next_mastery,
        "struggling_concepts": struggling_concepts
    }