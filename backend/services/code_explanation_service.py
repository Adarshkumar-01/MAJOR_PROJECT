import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:6.7b"


def explain_code(code):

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