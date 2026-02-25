import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:6.7b"


def generate_adaptive_problem(concept: str, mastery_score: int):

    if mastery_score >= 80:
        difficulty_instruction = """
Generate a harder variation of this concept.
Add edge cases or constraints.
Make it more challenging.
"""
    elif mastery_score >= 40:
        difficulty_instruction = """
Generate a standard practice problem for this concept.
Moderate difficulty.
"""
    else:
        difficulty_instruction = """
Generate a simple beginner-friendly problem.
Keep it easy and guided.
"""

    prompt = f"""
You are an expert Java programming tutor.

Concept: {concept}

Student mastery score: {mastery_score}

{difficulty_instruction}

Only return the problem statement.
Do NOT include solution.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response_json = response.json()
        return response_json.get("response", "Problem generation failed.")
    except Exception as e:
        return f"AI generation failed: {str(e)}"