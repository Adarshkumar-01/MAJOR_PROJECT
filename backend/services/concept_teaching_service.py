import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:6.7b"


def generate_concept_explanation(concept: str, level: str):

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