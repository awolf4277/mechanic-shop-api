import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Ensure "instance" directory exists (where the SQLite file will live)
INSTANCE_DIR = BASE_DIR / "instance"
INSTANCE_DIR.mkdir(parents=True, exist_ok=True)

DB_FILE = INSTANCE_DIR / "mechanic_shop.db"
DEFAULT_SQLITE = f"sqlite:///{DB_FILE.as_posix()}"

class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", DEFAULT_SQLITE)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_SORT_KEYS = False
