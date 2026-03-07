import json
import re
from typing import Any, Dict, List, Optional


def safe_json_loads(text: str) -> Any:
    """
    Best-effort JSON parsing for LLM outputs that may wrap JSON in text.
    """
    text = text.strip()
    # Try direct
    try:
        return json.loads(text)
    except Exception:
        pass

    # Try extract first JSON object/array
    match = re.search(r"(\{[\s\S]*\}|\[[\s\S]*\])", text)
    if match:
        try:
            return json.loads(match.group(1))
        except Exception:
            return None
    return None


def normalize_text(s: str) -> str:
    s = s.lower().strip()
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"[^\w\s]", "", s)
    return s


def chunk_sources_for_prompt(sources: List[Dict[str, Any]], limit: int = 6) -> str:
    lines: List[str] = []
    for item in sources[:limit]:
        title = (item.get("title") or "").strip()
        url = (item.get("url") or "").strip()
        content = (item.get("content") or item.get("snippet") or "").strip()
        if content:
            content = re.sub(r"\s+", " ", content)
        lines.append(f"- {title}\n  {url}\n  {content}".strip())
    return "\n".join(lines).strip()


def pick_language_fallback(text: str) -> str:
    """
    Very rough fallback language guess when Whisper/LLM doesn't provide language.
    """
    # Basic script heuristics
    for ch in text:
        code = ord(ch)
        if 0x0B80 <= code <= 0x0BFF:
            return "ta"
        if 0x0900 <= code <= 0x097F:
            return "hi"
        if 0x0C00 <= code <= 0x0C7F:
            return "te"
    return "en"


def format_whatsapp_reply(result: Dict[str, Any]) -> str:
    claim = result.get("claim") or ""
    verdict = (result.get("verdict") or "uncertain").upper()
    confidence = result.get("confidence") if result.get("confidence") is not None else 0
    explanation = result.get("explanation") or ""
    virality_score = result.get("virality_score") if result.get("virality_score") is not None else 1
    counter_message = result.get("counter_message") or ""
    sources = result.get("sources") or []

    sources_block = ""
    if sources:
        # keep it short for WhatsApp
        short = sources[:3]
        sources_block = "\n\nSources:\n" + "\n".join([f"- {u}" for u in short])

    return (
        "⚠ Fact Check Result\n\n"
        f"Claim: {claim}\n\n"
        f"Verdict: {verdict}\n\n"
        f"Confidence: {confidence}%\n\n"
        "Explanation:\n"
        f"{explanation}\n\n"
        f"Virality Risk: {virality_score}/10\n\n"
        "Correction Message:\n"
        f"{counter_message}"
        f"{sources_block}"
    )

