from fastapi import APIRouter
from pydantic import BaseModel
from app.engines.rule_engine import check_red_flags, route_non_emergency
from app.engines.country_adapter import load_country

router = APIRouter()


class TriageRequest(BaseModel):
    input_text: str
    country_code: str = "IN"


@router.post("/triage")
def triage(req: TriageRequest):

    country = load_country(req.country_code)

    # STEP 1 — Emergency override (authoritative)
    if check_red_flags(req.input_text):
        return {
            "urgency": "emergency",
            "emergency_number": country["emergency_primary"],
            "deterministic_triggered": True
        }

    # STEP 2 — Normal routing
    urgency = route_non_emergency(req.input_text)

    return {
        "urgency": urgency,
        "emergency_number": None,
        "deterministic_triggered": False
    }