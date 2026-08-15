import re


def detect_algorithm(code: str):

    code_lower = code.lower()

    # -------------------------
    # Binary Search
    # -------------------------
    if (
        "binarysearch" in code_lower
        or ("mid" in code_lower and re.search(r"/\s*2", code_lower))
    ):
        return "Binary Search"

    # -------------------------
    # Merge Sort
    # -------------------------
    if "merge(" in code_lower and "sort(" in code_lower:
        return "Merge Sort"

    # -------------------------
    # Bubble Sort
    # -------------------------
    if "swap" in code_lower and code_lower.count("for") >= 2:
        return "Bubble Sort"

    # -------------------------
    # Selection Sort
    # -------------------------
    if "min_idx" in code_lower or "minindex" in code_lower:
        return "Selection Sort"

    # -------------------------
    # Linear Search
    # -------------------------
    if re.search(r"for\s*\(.*\)", code_lower) and "arr[i]" in code_lower:
        return "Linear Search"

    return "Unknown"