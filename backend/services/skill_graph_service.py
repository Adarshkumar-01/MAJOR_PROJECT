from ..models.mastery import Mastery
from ..models.concept import Concept


def generate_skill_graph(db, user_id):

    masteries = db.query(Mastery).filter(
        Mastery.user_id == user_id
    ).all()

    skill_graph = []

    for m in masteries:

        concept = db.query(Concept).filter(
            Concept.id == m.concept_id
        ).first()

        score = m.mastery_score

        if score >= 70:
            level = "Strong"
        elif score >= 40:
            level = "Average"
        else:
            level = "Weak"

        skill_graph.append({
            "concept": concept.topic,
            "mastery_score": score,
            "level": level
        })

    return skill_graph