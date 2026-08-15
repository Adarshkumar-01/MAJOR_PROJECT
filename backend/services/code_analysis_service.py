import re


def analyze_java_code(code: str, execution_error: str):
    """
    STRICT multi-dimensional evaluation
    """

    code_stripped = code.strip()

    # ==============================
    # 1️⃣ Correctness Score
    # ==============================
    correctness_score = 100 if execution_error == "" else 0

    # ==============================
    # 2️⃣ Complexity Score
    # ==============================
    loop_count = len(re.findall(r"\b(for|while)\b", code))
    if_count = len(re.findall(r"\bif\b", code))
    method_count = len(re.findall(r"\b(public|private|static)\b", code))

    complexity_score = (loop_count * 20) + (if_count * 10) + (method_count * 5)

    # Penalize extremely short logic
    if len(code_stripped.split("\n")) <= 5:
        complexity_score -= 30

    complexity_score = max(0, min(100, complexity_score))

    # ==============================
    # 3️⃣ Style Score
    # ==============================
    lines = code.split("\n")
    long_lines = [line for line in lines if len(line) > 120]

    # Variable name detection
    variables = re.findall(r"\b(int|double|String|boolean)\s+([a-zA-Z_][a-zA-Z0-9_]*)", code)
    short_names = [name for _, name in variables if len(name) <= 1]

    # Check comments
    comment_count = len(re.findall(r"//", code))

    style_score = 100

    if long_lines:
        style_score -= 15

    if short_names:
        style_score -= 15

    if comment_count == 0:
        style_score -= 10

    # Penalize repeated variable names
    var_names = [name for _, name in variables]
    if len(var_names) != len(set(var_names)):
        style_score -= 10

    style_score = max(0, style_score)

    # ==============================
    # 4️⃣ Hardcoded Output Detection
    # ==============================
    hardcoded_patterns = [
        r'System\.out\.print\(".*"\);',
        r'System\.out\.println\(".*"\);'
    ]

    hardcoded_penalty = 0
    for pattern in hardcoded_patterns:
        if re.search(pattern, code):
            hardcoded_penalty += 20

    # ==============================
    # 5️⃣ Final Weighted Score
    # ==============================
    final_score = (
        correctness_score * 0.5 +
        complexity_score * 0.25 +
        style_score * 0.25
    )

    final_score -= hardcoded_penalty
    final_score = max(0, min(100, final_score))

    return {
        "correctness_score": correctness_score,
        "complexity_score": complexity_score,
        "style_score": style_score,
        "hardcoded_penalty": hardcoded_penalty,
        "final_score": round(final_score, 2)
    }