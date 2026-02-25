import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"

VALID_COMPLEXITIES = [
    "O(1)",
    "O(log n)",
    "O(n)",
    "O(n log n)",
    "O(n^2)",
    "O(n^3)",
    "O(2^n)",
    "Recursive"
]


def ai_estimate_complexity(code: str):

    prompt = f"""
Analyze the time complexity of this Java code.

If it uses recursion, do NOT just say Recursive.
Instead return the overall time complexity.

Return ONLY one exact value from this list:

O(1)
O(log n)
O(n)
O(n log n)
O(n^2)
O(n^3)
O(2^n)

Code:
{code}
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "stream": False
            },
            timeout=30
        )

        result = response.json()
        ai_output = result.get("response", "").strip()

        # Clean first line only
        ai_output = ai_output.split("\n")[0].strip()

        if ai_output in VALID_COMPLEXITIES:
            return ai_output

        return None

    except Exception:
        return None