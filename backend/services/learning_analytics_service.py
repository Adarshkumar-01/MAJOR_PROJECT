def analyze_learning_progress(masteries, concepts):

    strong = []
    weak = []

    total_attempts = 0
    total_mastery = 0

    for mastery in masteries:

        concept_name = None

        for c in concepts:
            if c.id == mastery.concept_id:
                concept_name = c.topic
                break

        if mastery.mastery_score >= 70:
            strong.append(concept_name)

        elif mastery.mastery_score < 40:
            weak.append(concept_name)

        total_attempts += mastery.attempts
        total_mastery += mastery.mastery_score

    avg_mastery = total_mastery / len(masteries) if masteries else 0

    if avg_mastery >= 70:
        learning_speed = "Fast"

    elif avg_mastery >= 40:
        learning_speed = "Moderate"

    else:
        learning_speed = "Slow"

    recommendation = None

    if weak:
        recommendation = f"Focus more on {weak[0]}"

    else:
        recommendation = "Keep progressing to next concepts"

    return {
        "strong_concepts": strong,
        "weak_concepts": weak,
        "learning_speed": learning_speed,
        "practice_recommendation": recommendation
    }