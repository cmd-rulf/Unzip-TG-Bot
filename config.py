import os
from dotenv import load_dotenv

load_dotenv()


def _env_int(name: str, default: int) -> int:
    raw = os.environ.get(name)
    if raw is None or not raw.strip():
        return default
    try:
        return int(raw.strip())
    except ValueError as e:
        raise ValueError(f"Environment variable {name} must be an integer, got {raw!r}.") from e


API_ID = _env_int("API_ID", 34012357)
API_HASH = os.environ.get("API_HASH", "a3d761eab4a0a94676d7258cff4dd576").strip()
BOT_TOKEN = os.environ.get("BOT_TOKEN", "9091408552:AAGqpsgqkj-antfIuVyB-tMi_917arcaNBk").strip()
MONGO_URI = os.environ.get("MONGO_URI", "mongodb+srv://Ramzy:Ramzy@cluster0.od4yk.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0").strip()
DATABASE_NAME = os.environ.get("DATABASE_NAME", "zipextractor").strip() or "zipextractor"

# Comma-separated admin IDs
ADMIN_IDS = []
for _raw_id in os.environ.get("ADMIN_IDS", "9112819377").split(","):
    _stripped = _raw_id.strip()
    if _stripped:
        try:
            ADMIN_IDS.append(int(_stripped))
        except ValueError as e:
            raise ValueError(f"Invalid admin user ID in ADMIN_IDS: {_stripped!r}.") from e

MAX_FILE_SIZE_MB = _env_int("MAX_FILE_SIZE_MB", 2000)
MAX_EXTRACT_SIZE_MB = _env_int("MAX_EXTRACT_SIZE_MB", 4096)
FREE_DAILY_LIMIT = _env_int("FREE_DAILY_LIMIT", 3)
PREMIUM_DAILY_LIMIT = _env_int("PREMIUM_DAILY_LIMIT", 0) # 0 = Unlimited
PREMIUM_DEFAULT_DAYS = _env_int("PREMIUM_DEFAULT_DAYS", 30)
TIMEZONE = os.environ.get("TIMEZONE", "Asia/Kolkata").strip() or "Asia/Kolkata"


def validate_config():
    """Verify required environment variables are configured before starting the bot."""
    missing = []
    if not API_ID:
        missing.append("API_ID")
    if not API_HASH:
        missing.append("API_HASH")
    if not BOT_TOKEN:
        missing.append("BOT_TOKEN")
    if not MONGO_URI:
        missing.append("MONGO_URI")
    if missing:
        raise RuntimeError(f"Missing required environment variable(s): {', '.join(missing)}")
