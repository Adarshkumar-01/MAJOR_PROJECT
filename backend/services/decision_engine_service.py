def decide_next_action(
    is_correct,
    mastery_score,
    attempts,
    practice_completed
):

    # ✅ Wrong submission
    if not is_correct:

        if attempts >= 3:
            return {
                "next_action": "learn_again",
                "message": (
                    "Revise concept and try again."
                )
            }

        return {
            "next_action": "retry",
            "message": (
                "Retry the problem."
            )
        }

    # ✅ Correct but more practice needed
    if mastery_score >= 70 and not practice_completed:

        return {
            "next_action": "next_problem",
            "message": (
                "Solve more problems "
                "to complete practice requirement."
            )
        }

    # ✅ Fully completed
    if mastery_score >= 70 and practice_completed:

        return {
            "next_action": "next_concept",
            "message": (
                "Concept completed successfully."
            )
        }

    # ✅ Default
    return {
        "next_action": "retry",
        "message": (
            "Keep practicing."
        )
    }