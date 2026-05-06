import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    database_url: str = os.getenv(
        "DATABASE_URL", "postgresql://postgres:p%40ssword1@localhost:5432/ebook2latex_db"
    )
    frontend_origin: str = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
    upload_dir: str = os.getenv("UPLOAD_DIR", "uploads")


settings = Settings()

