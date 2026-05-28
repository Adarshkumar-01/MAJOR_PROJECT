import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL"
)

OLLAMA_URL = os.getenv(
    "OLLAMA_URL"
)

MODEL_NAME = os.getenv(
    "MODEL_NAME"
)

JWT_SECRET_KEY = os.getenv(
    "JWT_SECRET_KEY"
)