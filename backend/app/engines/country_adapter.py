import json
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent.parent

def load_country(country_code: str):
    if country_code == "IN":
        path = BASE_PATH / "countries" / "countries_india.json"
        with open(path) as f:
            return json.load(f)

    # default fallback
    return {
        "country_code": "IN",
        "emergency_primary": "112"
    }