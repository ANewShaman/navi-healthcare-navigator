import json
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent.parent
RULES_PATH = BASE_PATH / "rules" / "red_flags.json"

# Load once at startup, not per request
_RED_FLAGS = json.loads(RULES_PATH.read_text(encoding="utf-8"))


def check_red_flags(input_text: str) -> bool:
    text = input_text.lower()
    for lang_key, phrases in _RED_FLAGS.items():
        for phrase in phrases:
            if phrase in text:
                return True
    return False


def route_non_emergency(input_text: str) -> str:
    text = input_text.lower()
    if "fever" in text or "bukhar" in text:
        return "urgent"
    return "standard"