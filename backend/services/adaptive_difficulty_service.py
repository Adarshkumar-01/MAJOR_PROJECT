def get_difficulty(mastery_score: int):

    if mastery_score <= 30:
        return "easy"

    elif mastery_score <= 70:
        return "medium"

    else:
        return "hard"