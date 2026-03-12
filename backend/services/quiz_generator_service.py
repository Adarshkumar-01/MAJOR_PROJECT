import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:6.7b"


def generate_quiz(concept: str):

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