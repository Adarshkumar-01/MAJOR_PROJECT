from ..models.submission import Submission
from ..models.mastery import Mastery
from ..models.concept import Concept
from ..models.badge import Badge


def generate_dashboard(db, user_id):

    # Total submissions
    total_submissions = db.query(Submission).filter(
        Submission.user_id == user_id
    ).count()

    # All mastery records
    masteries = db.query(Mastery).filter(
        Mastery.user_id == user_id
    ).all()

    mastered_concepts = 0
    weak_concepts = []
    total_score = 0

    for m in masteries:

        concept = db.query(Concept).filter(
            Concept.id == m.concept_id
        ).first()

        total_score += m.mastery_score

        if m.mastery_score >= 70:
            mastered_concepts += 1
        else:
            weak_concepts.append(concept.topic)

    average_mastery = 0

    if masteries:
        average_mastery = total_score / len(masteries)

    # Badges
    badges = db.query(Badge).filter(
        Badge.user_id == user_id
    ).all()

    badge_list = [b.badge_name for b in badges]

    return {
        "total_submissions": total_submissions,
        "mastered_concepts": mastered_concepts,
        "weak_concepts": weak_concepts,
        "average_mastery": round(average_mastery, 2),
        "badges": badge_list
    }