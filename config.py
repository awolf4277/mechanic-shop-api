import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

FLASK_ENV = os.getenv("FLASK_ENV", "development")
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-me")
MYSQL_URL = os.getenv("MYSQL_URL", "")
SQLITE_DB = os.getenv("SQLITE_DB", "mechanic_shop.db")
PORT = int(os.getenv("PORT", 5001))

if MYSQL_URL.strip():
    SQLALCHEMY_DATABASE_URI = MYSQL_URL
else:
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{BASE_DIR / SQLITE_DB}"

SQLALCHEMY_TRACK_MODIFICATIONS = False
