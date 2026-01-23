import os
from pathlib import Path
from pydantic_settings import BaseSettings

# config.py is in backend/app/core/
# We need to go up 3 levels to reach backend/ and 4 to reach project root (d:/phase 3)
ROOT_DIR = Path(__file__).resolve().parent.parent.parent.parent
ENV_PATH = ROOT_DIR / ".env"

class Settings(BaseSettings):
    app_name: str = "Evolution of Todo API"
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./todo.db")
    secret_key: str = os.getenv("SECRET_KEY", "supersecretkey")
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    better_auth_secret: str = os.getenv("BETTER_AUTH_SECRET", "secret")
    better_auth_url: str = os.getenv("BETTER_AUTH_URL", "http://localhost:3000")
    openrouter_api_key: str = ""
    next_public_api_url: str = ""

    class Config:
        env_file = str(ENV_PATH)
        extra = "ignore"
        case_sensitive = False

settings = Settings()
