import os
from pathlib import Path
from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(REPO_ROOT / ".env")

def _require(name: str) -> str:
    v = os.getenv(name)
    if not v:
        raise RuntimeError(f"Missing required env var: {name}. See .env.example")
    return v

X_BEARER_TOKEN = _require("X_BEARER_TOKEN")
X_API_KEY = _require("X_API_KEY")
X_API_SECRET = _require("X_API_SECRET")
GOOGLE_FACT_CHECK_API_KEY = _require("GOOGLE_FACT_CHECK_API_KEY")
AUTHOR_HASH_SALT = _require("AUTHOR_HASH_SALT")
DB_PATH = REPO_ROOT / os.getenv("DB_PATH", "data/research.db")