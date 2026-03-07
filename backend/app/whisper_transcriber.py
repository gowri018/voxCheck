from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional

from .config import settings


def transcribe_audio(file_path: str) -> Dict[str, Optional[str]]:
    """
    Transcribe an audio file using OpenAI Whisper.

    Returns:
      { "text": "...", "language": "ta/hi/te/en/..." }
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Audio file not found: {file_path}")

    # Fallback (still runnable without keys for hackathon demos)
    if not settings.OPENAI_API_KEY:
        return {"text": "", "language": None}

    from openai import OpenAI  # lazy import

    client = OpenAI(api_key=settings.OPENAI_API_KEY)

    with path.open("rb") as f:
        # Use verbose_json to get language where available
        resp = client.audio.transcriptions.create(
            model=settings.WHISPER_MODEL,
            file=f,
            response_format="verbose_json",
        )

    text = getattr(resp, "text", None) or ""
    language = getattr(resp, "language", None)
    return {"text": text, "language": language}

