import json
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent.parent
RULES_PATH = BASE_PATH / "rules" / "red_flags.json"


def load_red_flags():
    with open(RULES_PATH) as f:
        return json.load(f)


# Load once at startup, not per request
_RED_FLAGS = load_red_flags()

def check_red_flags(input_text: str):
    text = input_text.lower()
    rules = _RED_FLAGS
    
    # Check global rules
    for phrase in rules.get("global", []):
        if phrase in text:
            return True

    # Check Hindi rules
    for phrase in rules.get("hi", []):
        if phrase in text:
            return True

    return False


def route_non_emergency(input_text: str):
    text = input_text.lower()

    if "fever" in text or "bukhar" in text:
        return "urgent"

    return "standard"