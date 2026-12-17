from src.utils import safe_parse_json


def test_plain_json_is_parsed():
    data = safe_parse_json('{"summary": "ok", "urgency_level": "LOW"}')
    assert data["summary"] == "ok"
    assert data["urgency_level"] == "LOW"


def test_markdown_fenced_json_is_parsed():
    text = '```json\n{"summary": "fenced", "urgency_level": "HIGH"}\n```'
    assert safe_parse_json(text)["urgency_level"] == "HIGH"


def test_invalid_json_falls_back_safely():
    data = safe_parse_json("this is not json")
    assert data["urgency_level"] == "UNKNOWN"
    assert data["recommended_next_steps"] == ["Please consult a doctor immediately."]
