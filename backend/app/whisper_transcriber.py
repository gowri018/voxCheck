from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional

from .config import get_openai_key, settings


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
    api_key = get_openai_key()
    if not api_key:
        return {"text": "", "language": None}

    from openai import OpenAI  # lazy import

    client = OpenAI(api_key=api_key)

    try:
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
    except Exception:
        # On quota / network / other failures, degrade gracefully instead of crashing WhatsApp flow.
        return {"text": "", "language": None}

