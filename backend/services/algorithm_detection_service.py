import re


def detect_algorithm(code: str):

    code_lower = code.lower()

    # Binary Search
    if (
        "mid" in code_lower
        and "while" in code_lower
        and re.search(r"/\s*2", code_lower)
    ):
        return "Binary Search"

    # Recursive Binary Search
    if "binarysearch(" in code_lower and "mid" in code_lower:
        return "Binary Search"

    # Merge Sort
    if "merge(" in code_lower and "sort(" in code_lower:
        return "Merge Sort"

    # Bubble Sort
    if "for" in code_lower and "swap" in code_lower:
        return "Bubble Sort"

    # Selection Sort
    if "min_idx" in code_lower or "minindex" in code_lower:
        return "Selection Sort"

    # Linear Search
    if "for" in code_lower and "if(arr[i]" in code_lower:
        return "Linear Search"

    return "Unknown"