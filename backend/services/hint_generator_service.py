import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:6.7b"


def generate_hint(code: str, error: str, concept: str):

    prompt = f"""
You are an expert programming tutor.

A student is solving a problem related to: {concept}

Student code:
{code}

Compiler/runtime error:
{error}

Generate 3 progressive hints.

Rules:
- Do NOT give the final solution
- Help the student discover the mistake
- Make hints increasingly specific

Return format:

Hint 1:
<text>

Hint 2:
<text>

Hint 3:
<text>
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

        return f"Hint generation failed: {str(e)}"