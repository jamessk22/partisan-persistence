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

REDDIT_CLIENT_ID = _require("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = _require("REDDIT_CLIENT_SECRET")
REDIT_USER_AGENT = _require("REDDIT_USER_AGENT")
AUTHOR_HASH_SALT = _require("AUTHOR_HASH_SALT")
DB_PATH = REPO_ROOT / os.getenv("DB_PATH", "data/research.db")