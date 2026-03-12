import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:6.7b"


def generate_question(concept):

    prompt = f"""
Generate ONE beginner Java programming practice problem.

Concept: {concept}

Return the answer in this format:

Question: <question>
Difficulty: <easy/medium>
Hint: <hint>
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
        result = data.get("response", "")

        return result.strip()

    except Exception as e:

        return f"AI question generation failed: {str(e)}"