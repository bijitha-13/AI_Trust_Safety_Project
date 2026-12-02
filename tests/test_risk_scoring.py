import pytest

from src.risk_scoring import get_risk_level


def test_low_risk():
    assert get_risk_level(10) == "Low"


def test_medium_risk():
    assert get_risk_level(30) == "Medium"


def test_high_risk():
    assert get_risk_level(60) == "High"


def test_critical_risk():
    assert get_risk_level(90) == "Critical"

def test_score_20():
    assert get_risk_level(20) == "Medium"


def test_score_50():
    assert get_risk_level(50) == "High"


def test_score_80():
    assert get_risk_level(80) == "Critical"


def test_negative_score():
    with pytest.raises(ValueError):
        get_risk_level(-10)


def test_score_above_100():
    with pytest.raises(ValueError):
        get_risk_level(120)


def test_text_input():
    with pytest.raises(ValueError):
        get_risk_level("hello")


def test_boolean_input():
    with pytest.raises(ValueError):
        get_risk_level(True)
