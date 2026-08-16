import requests

from ..config import (
    OLLAMA_URL,
    MODEL_NAME
)

def generate_examples(concept: str):

    # Quick config validation
    if not OLLAMA_URL or not MODEL_NAME or OLLAMA_URL.strip().lower() in ("none", ""):
        return (
            "Example generation failed: OLLAMA_URL or MODEL_NAME is not configured. "
            "Start Ollama and set OLLAMA_URL and MODEL_NAME in backend .env."
        )


    prompt = f"""
You are a programming tutor.

Generate 3 simple Java examples for the concept: {concept}

Return format:

Example 1 Title:
<text>

Code:
<java code>

Example 2 Title:
<text>

Code:
<java code>

Example 3 Title:
<text>

Code:
<java code>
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

        return f"Example generation failed: {str(e)}"