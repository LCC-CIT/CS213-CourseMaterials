import pytest

from triage import triage as t


def test_parse_answer_reads_plain_json():
    result = t.parse_answer('{"category": "bug", "priority": "high", "summary": "No printing"}')
    assert result["category"] == "bug"


def test_parse_answer_ignores_text_around_the_json():
    text = (
        'Sure! Here it is:\n```json\n'
        '{"category": "how-to", "priority": "low", "summary": "x"}\n```'
    )
    assert t.parse_answer(text)["category"] == "how-to"


def test_parse_answer_rejects_unknown_category():
    with pytest.raises(ValueError):
        t.parse_answer('{"category": "urgent", "priority": "high", "summary": "x"}')


def test_triage_uses_the_model_answer(monkeypatch):
    def fake_ask(client, system_prompt, user_prompt):
        return '{"category": "billing", "priority": "medium", "summary": "Charged twice"}'

    monkeypatch.setattr(t.llm, "ask", fake_ask)
    assert t.triage(None, "I was charged twice.")["category"] == "billing"
