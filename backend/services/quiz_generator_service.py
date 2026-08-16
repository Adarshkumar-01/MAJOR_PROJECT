import requests
from ..config import (
    OLLAMA_URL,
    MODEL_NAME
)

def generate_quiz(concept: str):

    # Quick config validation
    if not OLLAMA_URL or not MODEL_NAME or OLLAMA_URL.strip().lower() in ("none", ""):
        return (
            "Quiz generation failed: OLLAMA_URL or MODEL_NAME is not configured. "
            "Start Ollama and set OLLAMA_URL and MODEL_NAME in backend .env."
        )


    prompt = f"""
You are a programming tutor.

Create 3 multiple-choice questions for the concept: {concept}

Each question must include:
- Question
- 4 options
- Correct answer

Return format:

Question:
<text>

Options:
A) ...
B) ...
C) ...
D) ...

Answer:
<option text>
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

        result = response.json()

        return result.get("response", "").strip()

    except Exception as e:

        return f"Quiz generation failed: {str(e)}"