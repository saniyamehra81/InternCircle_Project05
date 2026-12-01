import json
import time
from pathlib import Path
from typing import Optional, Dict, Any


CACHE_FILE = Path(__file__).resolve().parent / "weather_cache.json"
CACHE_SECONDS = 600  # 10 minutes


def get_cached_weather(city: str) -> Optional[Dict[str, Any]]:
    """Return cached weather if it is less than 10 minutes old."""
    if not CACHE_FILE.exists():
        return None

    try:
        cache = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        entry = cache.get(city.strip().lower())

        if entry and time.time() - entry["saved_at"] < CACHE_SECONDS:
            return entry["data"]
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        return None

    return None


def save_cached_weather(city: str, data: Dict[str, Any]) -> None:
    """Save a weather result with its timestamp."""
    cache = {}

    if CACHE_FILE.exists():
        try:
            cache = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            cache = {}

    cache[city.strip().lower()] = {
        "saved_at": time.time(),
        "data": data,
    }

    try:
        CACHE_FILE.write_text(
            json.dumps(cache, indent=4),
            encoding="utf-8",
        )
    except OSError as error:
        print(f"Warning: Could not save cache: {error}")
