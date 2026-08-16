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

# Blockchain (AchievementRegistry smart contract)

WEB3_PROVIDER_URL = os.getenv(
    "WEB3_PROVIDER_URL"
)

CONTRACT_ADDRESS = os.getenv(
    "CONTRACT_ADDRESS"
)

DEPLOYER_PRIVATE_KEY = os.getenv(
    "DEPLOYER_PRIVATE_KEY"
)

CHAIN_ID = os.getenv(
    "CHAIN_ID"
)