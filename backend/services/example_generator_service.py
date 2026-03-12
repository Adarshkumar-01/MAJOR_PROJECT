import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:6.7b"


def generate_examples(concept: str):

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