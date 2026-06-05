from app.services.decision_engine import make_decision


def test_decision_engine_returns_required_fields():
    decision = make_decision("build production auth architecture", "security")
    assert decision["best_option"]
    assert decision["risk_level"] == "high"
    assert 0 <= decision["confidence"] <= 1

