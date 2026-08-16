from ..models.mastery import Mastery


def generate_leaderboard(db):

    masteries = db.query(Mastery).all()

    user_scores = {}

    for m in masteries:

        if m.user_id not in user_scores:
            user_scores[m.user_id] = {
                "total_score": 0,
                "mastered_concepts": 0
            }

        user_scores[m.user_id]["total_score"] += m.mastery_score

        if m.mastery_score >= 70:
            user_scores[m.user_id]["mastered_concepts"] += 1

    leaderboard = []

    for user_id, data in user_scores.items():

        leaderboard.append({
            "user_id": user_id,
            "total_score": data["total_score"],
            "mastered_concepts": data["mastered_concepts"]
        })

    leaderboard.sort(
        key=lambda x: x["total_score"],
        reverse=True
    )

    return leaderboard[:10]