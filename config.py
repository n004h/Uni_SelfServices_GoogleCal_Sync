import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

DEBUG = int(os.getenv("DEBUG", "0"))

SELFSERVICE_USER_ID = os.getenv("SELFSERVICE_USER_ID")
SELFSERVICE_HASH = os.getenv("SELFSERVICE_HASH")

GOOGLE_CALENDAR_ID = os.getenv("GOOGLE_CALENDAR_ID")

GOOGLE_CREDENTIALS_FILE = (
    BASE_DIR / os.getenv("GOOGLE_CREDENTIALS_FILE", "credentials.json")
)