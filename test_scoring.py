# tests/test_scoring.py
import json
import types
from app.scoring import map_score_to_action

def make_fake_response(content_str: str):
    return types.SimpleNamespace(
        choices=[types.SimpleNamespace(message=types.SimpleNamespace(content=content_str))]
    )

def test_map_score_to_action():
    assert map_score_to_action(90) == "invite_for_interview"
    assert map_score_to_action(80) == "invite_for_interview"
    assert map_score_to_action(79) == "manual_review"
    assert map_score_to_action(50) == "manual_review"
    assert map_score_to_action(49) == "decline"

def test_llm_score_candidate_valid(monkeypatch):
    import openai
    from app.scoring import llm_score_candidate

    fake_json = json.dumps({
        "score": 86,
        "rationale": "Strong Python and AWS • Some ATS exposure",
        "strengths": ["Python", "AWS"],
        "gaps": ["Limited Manatal experience"],
        "remarks": "Promising candidate for automation work; recommend interview.",
        "outreach": "We'd like to invite you to a short interview to discuss your Python/AWS projects."
    })

    def fake_create(*args, **kwargs):
        return make_fake_response(fake_json)

    monkeypatch.setattr(openai.ChatCompletion, "create", fake_create)

    score, rationale, strengths, gaps, remarks, outreach = llm_score_candidate("cand", "job")
    assert score == 86
    assert "Python" in rationale or "AWS" in rationale
    assert isinstance(remarks, str) and remarks
    assert isinstance(outreach, str) and outreach

def test_llm_score_candidate_invalid_json(monkeypatch):
    import openai
    from app.scoring import llm_score_candidate

    def fake_create(*args, **kwargs):
        return make_fake_response("not-json")

    monkeypatch.setattr(openai.ChatCompletion, "create", fake_create)

    score, rationale, strengths, gaps, remarks, outreach = llm_score_candidate("cand", "job")
    assert score == 50
    assert "manual" in rationale.lower() or "parsing" in rationale.lower()