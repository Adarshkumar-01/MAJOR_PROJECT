def generate_adaptive_content(
    topic,
    mastery_score,
    attempts
):

    # ✅ Beginner Level
    if mastery_score < 30:

        return {
            "level": "beginner",

            "content_style": (
                "simple explanation"
            ),

            "learning_tip": (
                "Focus on basics with small examples."
            )
        }

    # ✅ Intermediate Level
    elif mastery_score < 70:

        return {
            "level": "intermediate",

            "content_style": (
                "moderate explanation"
            ),

            "learning_tip": (
                "Practice logic building."
            )
        }

    # ✅ Advanced Level
    else:

        return {
            "level": "advanced",

            "content_style": (
                "concise advanced explanation"
            ),

            "learning_tip": (
                "Focus on optimization and patterns."
            )
        }