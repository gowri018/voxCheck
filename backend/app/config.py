import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    # OpenAI / LLM
    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    WHISPER_MODEL: str = os.getenv("WHISPER_MODEL", "whisper-1")

    # Tavily search
    TAVILY_API_KEY: str | None = os.getenv("TAVILY_API_KEY")

    # Twilio / WhatsApp
    TWILIO_ACCOUNT_SID: str | None = os.getenv("TWILIO_ACCOUNT_SID")
    TWILIO_AUTH_TOKEN: str | None = os.getenv("TWILIO_AUTH_TOKEN")
    TWILIO_WHATSAPP_NUMBER: str | None = os.getenv("TWILIO_WHATSAPP_NUMBER")  # 'whatsapp:+123...'

    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./claims.db")

    # CORS / backend (comma-separated or '*')
    BACKEND_CORS_ORIGINS: str = os.getenv("BACKEND_CORS_ORIGINS", "*")


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()

