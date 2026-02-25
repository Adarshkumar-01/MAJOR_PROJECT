import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:6.7b"


def generate_hint(code: str, error: str, concept: str):

    prompt = f"""
You are an AI programming tutor.

Concept: {concept}

Student Code:
{code}

Compilation/Error Message:
{error}

Give a helpful hint to fix the problem.
Do NOT provide the full corrected solution.
Keep it short and educational.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload)
        response_json = response.json()
        return response_json.get("response", "No hint generated.")
    except Exception as e:
        return f"AI hint generation failed: {str(e)}"