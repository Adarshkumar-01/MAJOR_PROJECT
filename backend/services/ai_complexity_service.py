import requests
import re

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:6.7b"


def ai_estimate_complexity(code: str):

    prompt = f"""
Analyze the time complexity of the following Java code.

Return ONLY the Big-O notation.

Valid answers:
O(1)
O(log n)
O(n)
O(n log n)
O(n^2)
O(n^3)
O(2^n)
O(n!)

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
            timeout=60
        )

        data = response.json()

        ai_output = data.get("response", "")

        print("AI RAW RESPONSE:", ai_output)   # 🔍 Debug print

        # Extract Big-O from text
        match = re.search(r"O\([^)]+\)", ai_output)

        if match:
            complexity = match.group()
            return complexity

        return None

    except Exception as e:

        print("AI COMPLEXITY ERROR:", e)

        return None