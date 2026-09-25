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

# Needed by any ingestion, whatever the venue (hard rule 4).
AUTHOR_HASH_SALT = _require("AUTHOR_HASH_SALT")
DB_PATH = REPO_ROOT / os.getenv("DB_PATH", "data/research.db")

# X-era credentials. Optional: the X design is set aside (decisions log 2026-09-14), so
# nothing should fail to import just because these are absent. Code that calls the X or
# Google Fact Check APIs must check for None itself.
X_BEARER_TOKEN = os.getenv("X_BEARER_TOKEN")
X_API_KEY = os.getenv("X_API_KEY")
X_API_SECRET = os.getenv("X_API_SECRET")
GOOGLE_FACT_CHECK_API_KEY = os.getenv("GOOGLE_FACT_CHECK_API_KEY")
