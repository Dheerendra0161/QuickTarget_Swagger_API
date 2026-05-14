from dotenv import load_dotenv
import os
from pathlib import Path

# Force load .env from project root
BASE_DIR = Path(__file__).resolve().parent.parent.parent
env_path = BASE_DIR / ".env"

load_dotenv(env_path)

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL")

settings = Settings()

print("Loaded DB URL:", settings.DATABASE_URL)  # debug