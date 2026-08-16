import requests

from ..config import (
    OLLAMA_URL,
    MODEL_NAME
)


def explain_code(code):

    # Quick config validation
    if not OLLAMA_URL or not MODEL_NAME or OLLAMA_URL.strip().lower() in ("none", ""):
        return (
            "Code explanation failed: OLLAMA_URL or MODEL_NAME is not configured. "
            "Start Ollama and set OLLAMA_URL and MODEL_NAME in backend .env."
        )


    prompt = f"""
You are a programming tutor.

Explain what the following Java code does.

Code:
{code}

Rules:
- Explain in simple language
- Describe the logic step-by-step
- Do not rewrite the code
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

        return f"Code explanation failed: {str(e)}"