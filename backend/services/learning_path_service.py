from ..models.concept import Concept
from ..models.mastery import Mastery


def generate_learning_path(db, user_id):

    concepts = db.query(Concept).order_by(Concept.order_index).all()

    learning_path = []

    for concept in concepts:

        mastery = db.query(Mastery).filter(
            Mastery.user_id == user_id,
            Mastery.concept_id == concept.id
        ).first()

        score = mastery.mastery_score if mastery else 0

        if score < 70:

            learning_path.append({
                "concept": concept.topic,
                "mastery_score": score,
                "reason": "Low mastery score"
            })

    return learning_path[:3]