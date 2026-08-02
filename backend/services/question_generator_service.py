from unittest import result
from urllib import response

import requests
import json
from config import (
    OLLAMA_URL,
    MODEL_NAME
)

def generate_question(concept: str, difficulty: str):

    prompt = f"""
You are an expert Java programming tutor.

Generate ONE Java programming practice problem.

Concept:
{concept}

Difficulty:
{difficulty}

Return ONLY valid JSON.

Do NOT return markdown.
Do NOT return explanation.
Do NOT wrap JSON inside ```.

Return EXACTLY this format:

{{
    "question":"",

    "hint":"",

    "sample_input":"",

    "sample_output":"",

    "expected_output":"",

    "hidden_test_cases":[
        {{
            "input":"",
            "output":""
        }}
    ]
}}

Rules:

1. The question must match the concept.

2. Difficulty must match exactly.

3. expected_output must match sample_input.

4. hidden_test_cases must be different from sample_input.

5. Return valid JSON only.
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

        result = data.get("response", "").strip()

        try:

            return json.loads(result)

        except Exception:

            return {

        "error": "Invalid AI JSON response",

        "raw_response": result

    }

    except Exception as e:

        return f"AI question generation failed: {str(e)}"


print(generate_question("Variables","easy"))