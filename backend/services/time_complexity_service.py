import re


def estimate_time_complexity(code: str):

    lines = code.split("\n")

    max_depth = 0
    current_depth = 0
    stack = []

    for line in lines:
        stripped = line.strip()

        # Detect loop start
        if re.search(r"\b(for|while)\b", stripped):
            current_depth += 1
            max_depth = max(max_depth, current_depth)
            stack.append("loop")

        # Detect block end
        if "}" in stripped and stack:
            popped = stack.pop()
            if popped == "loop":
                current_depth -= 1

    # ----------------------
    # Improved Recursion Detection
    # ----------------------
    recursion_detected = False

    method_matches = re.findall(r"public\s+static\s+\w+\s+(\w+)\(", code)

    for method_name in method_matches:

        # Remove method declaration
        code_without_declaration = re.sub(
            rf"public\s+static\s+\w+\s+{method_name}\s*\(",
            "",
            code
        )

        if re.search(rf"\b{method_name}\s*\(", code_without_declaration):
            recursion_detected = True
            break

    # ----------------------
    # Big-O Estimation
    # ----------------------

    if recursion_detected:
        estimated_complexity = "Recursive"
        performance_risk = "High"

    elif max_depth >= 3:
        estimated_complexity = "O(n^3)"
        performance_risk = "High"

    elif max_depth == 2:
        estimated_complexity = "O(n^2)"
        performance_risk = "Medium"

    elif max_depth == 1:
        estimated_complexity = "O(n)"
        performance_risk = "Low"

    else:
        estimated_complexity = "O(1)"
        performance_risk = "Very Low"

    return {
        "estimated_time_complexity": estimated_complexity,
        "nesting_depth": max_depth,
        "recursion_detected": recursion_detected,
        "performance_risk": performance_risk
    }