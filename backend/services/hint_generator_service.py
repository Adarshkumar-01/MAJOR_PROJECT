import requests
from ..config import (
    OLLAMA_URL,
    MODEL_NAME
)


def generate_hint(code, error, concept, mastery_score):

    # Quick config validation
    if not OLLAMA_URL or not MODEL_NAME or OLLAMA_URL.strip().lower() in ("none", ""):
        return (
            "Hint generation failed: OLLAMA_URL or MODEL_NAME is not configured. "
            "Start Ollama and set OLLAMA_URL and MODEL_NAME in backend .env."
        )


    if mastery_score <= 30:
        hint_style = "very detailed hints for beginners"

    elif mastery_score <= 70:
        hint_style = "moderate hints without giving solution"

    else:
        hint_style = "short minimal hints for advanced students"

    prompt = f"""
You are a programming tutor.

Concept: {concept}

Student code:
{code}

Error:
{error}

Generate hints.

Hint style:
{hint_style}

Rules:
- Do NOT give the full solution
- Help the student discover the mistake
"""

    try:

        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        data = response.json()

        return data.get("response", "").strip()

    except Exception as e:

        return f"Hint generation failed: {str(e)}"