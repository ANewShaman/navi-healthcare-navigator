from app.engines.rule_engine import check_red_flags, route_non_emergency

def test_hindi_chest_pain_is_emergency():
    assert check_red_flags("seene mein dard hai") == True

def test_spanish_chest_pain_is_emergency():
    assert check_red_flags("dolor en el pecho") == True

def test_english_chest_pain_is_emergency():
    assert check_red_flags("chest pain") == True

def test_fever_is_not_emergency():
    assert check_red_flags("bukhar hai") == False

def test_fever_routes_urgent():
    assert route_non_emergency("bukhar hai") == "urgent"

def test_unknown_routes_standard():
    assert route_non_emergency("I feel weird") == "standard"