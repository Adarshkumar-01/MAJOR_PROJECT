import requests

from ..config import (
    OLLAMA_URL,
    MODEL_NAME
)

def generate_concept_explanation(concept: str, level: str):

    # Quick config validation
    if not OLLAMA_URL or not MODEL_NAME or OLLAMA_URL.strip().lower() in ("none", ""):
        return (
            "AI teaching failed: OLLAMA_URL or MODEL_NAME is not configured. "
            "Start Ollama and set OLLAMA_URL and MODEL_NAME in backend .env."
        )


    prompt = f"""
You are an expert programming tutor.

Explain the programming concept: {concept}

Teaching level: {level}

Return response in this structure:

Explanation:
<simple explanation>

Example:
<java code example>

Analogy:
<real world analogy>

Key Points:
- point 1
- point 2
- point 3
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

        explanation = data.get("response", "").strip()

        if explanation == "":
            return "AI failed to generate explanation."

        return explanation

    except Exception as e:

        return f"AI teaching failed: {str(e)}"