from ..services.time_complexity_service import estimate_time_complexity
from ..services.ai_complexity_service import ai_estimate_complexity


VALID_COMPLEXITIES = [
    "O(1)",
    "O(log n)",
    "O(n)",
    "O(n log n)",
    "O(n^2)",
    "O(n^3)",
    "O(2^n)"
]


def evaluate_performance(code: str):

    # Static estimation
    static_result = estimate_time_complexity(code)
    static_complexity = static_result["estimated_time_complexity"]

    # AI estimation
    ai_complexity = ai_estimate_complexity(code)

    # -------------------------
    # AI-first decision
    # -------------------------

    if ai_complexity in VALID_COMPLEXITIES:
        final_estimate = ai_complexity
    else:
        final_estimate = static_complexity

    return final_estimate