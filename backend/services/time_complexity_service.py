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
    # Detect recursion
    # ----------------------

    recursion_detected = False

    method_matches = re.findall(r"public\s+static\s+\w+\s+(\w+)\(", code)

    for method_name in method_matches:

        code_without_declaration = re.sub(
            rf"public\s+static\s+\w+\s+{method_name}\s*\(",
            "",
            code
        )

        if re.search(rf"\b{method_name}\s*\(", code_without_declaration):
            recursion_detected = True
            break

    # ----------------------
    # Detect Divide & Conquer
    # ----------------------

    divide_conquer_pattern = False

    if recursion_detected and re.search(r"\bmerge\b|\bsort\b|\bdivide\b", code):
        divide_conquer_pattern = True

    # ----------------------
    # Detect Binary Search
    # ----------------------

    binary_search_pattern = False

    if (
        re.search(r"while\s*\(.*<=.*\)", code)
        and re.search(r"mid\s*=", code)
        and re.search(r"/\s*2", code)
    ):
        binary_search_pattern = True

    # ----------------------
    # Detect Geometric Loop
    # ----------------------

    geometric_loop = False

    if re.search(r"\*\=\s*2", code) or re.search(r"/=\s*2", code):
        geometric_loop = True

    # ----------------------
    # Complexity Decision
    # ----------------------

    if divide_conquer_pattern:
        estimated_complexity = "O(n log n)"

    elif binary_search_pattern:
        estimated_complexity = "O(log n)"

    elif geometric_loop:
        estimated_complexity = "O(log n)"

    elif max_depth >= 3:
        estimated_complexity = "O(n^3)"

    elif max_depth == 2:
        estimated_complexity = "O(n^2)"

    elif max_depth == 1:
        estimated_complexity = "O(n)"

    else:
        estimated_complexity = "O(1)"

    return {
        "estimated_time_complexity": estimated_complexity,
        "nesting_depth": max_depth,
        "recursion_detected": recursion_detected
    }