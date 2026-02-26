# from services.time_complexity_service import estimate_time_complexity
# from services.ai_complexity_service import ai_estimate_complexity


# COMPLEXITY_ORDER = [
#     "O(1)",
#     "O(log n)",
#     "O(n)",
#     "O(n log n)",
#     "O(n^2)",
#     "O(n^3)",
#     "O(2^n)",
# ]


# def evaluate_performance(code: str):

#     static_result = estimate_time_complexity(code)
#     static_complexity = static_result["estimated_time_complexity"]

#     ai_complexity = ai_estimate_complexity(code)

#     # Default to static
#     final_estimate = static_complexity

#     # If AI valid and more severe → choose worst-case
#     if ai_complexity in COMPLEXITY_ORDER:
#         if COMPLEXITY_ORDER.index(ai_complexity) > COMPLEXITY_ORDER.index(static_complexity):
#             final_estimate = ai_complexity

#     return final_estimate

from services.time_complexity_service import estimate_time_complexity

def evaluate_performance(code: str):

    static_result = estimate_time_complexity(code)
    static_complexity = static_result["estimated_time_complexity"]

    # 🔒 AI disabled temporarily
    return static_complexity