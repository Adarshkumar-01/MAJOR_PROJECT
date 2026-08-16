from ..models.mastery import Mastery
from ..models.problem_progress import ProblemProgress
from ..models.concept import Concept


def is_concept_unlocked(db, user_id, concept_id):
    concepts = db.query(Concept).order_by(
        Concept.order_index
    ).all()

    unlock_next = True

    for c in concepts:

        mastery_record = db.query(Mastery).filter(
            Mastery.user_id == user_id,
            Mastery.concept_id == c.id
        ).first()

        mastery_score = (
            mastery_record.mastery_score
            if mastery_record else 0
        )

        progress = db.query(ProblemProgress).filter(
            ProblemProgress.user_id == user_id,
            ProblemProgress.concept_id == c.id
        ).first()

        easy_done = progress.easy_solved if progress else 0
        medium_done = progress.medium_solved if progress else 0
        hard_done = progress.hard_solved if progress else 0

        practice_completed = (
            easy_done >= 1
            and medium_done >= 1
            and hard_done >= 1
        )

        if c.id == concept_id:
            return unlock_next

        if mastery_score >= 70 and practice_completed:
            unlock_next = True
        else:
            unlock_next = False

    return False