import difflib
from ..models.submission import Submission


def detect_plagiarism(db, user_id, code):

    submissions = db.query(Submission).filter(
        Submission.user_id != user_id
    ).all()

    highest_similarity = 0
    matched_submission = None

    for s in submissions:

        similarity = difflib.SequenceMatcher(
            None,
            code,
            s.code_text
        ).ratio()

        similarity_percent = similarity * 100

        if similarity_percent > highest_similarity:
            highest_similarity = similarity_percent
            matched_submission = s.id

    status = "No plagiarism detected"

    if highest_similarity > 70:
        status = "High similarity detected"

    return {
        "plagiarism_score": round(highest_similarity, 2),
        "similar_submission_id": matched_submission,
        "status": status
    }