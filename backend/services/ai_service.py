import requests

from ..config import (
    OLLAMA_URL,
    MODEL_NAME
)


def generate_ai_review(code: str, error: str, concept: str):
    # Quick config validation
    if not OLLAMA_URL or not MODEL_NAME or OLLAMA_URL.strip().lower() in ("none", ""):
        return (
            "AI generation failed: OLLAMA_URL or MODEL_NAME is not configured. "
            "Start Ollama and set OLLAMA_URL and MODEL_NAME in backend .env."
        )

    if error:
        mode_instruction = """
The student code has errors.
Explain what might be wrong and give a helpful hint.
Do NOT provide full corrected solution.
Keep explanation short and educational.
"""
    else:
        mode_instruction = """
The code runs correctly.
Review the code quality and suggest improvements:
- Naming
- Structure
- Best practices
- Efficiency
Do NOT rewrite full solution.
Keep feedback constructive and short.
"""

    prompt = f"""
You are an expert Java programming tutor.

Concept: {concept}

Student Code:
{code}

Error (if any):
{error}

{mode_instruction}
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response_json = response.json()
        return response_json.get("response", "No AI feedback generated.")
    except Exception as e:
        return f"AI generation failed: {str(e)}"