import json

import pytest

import app
import cascade
from cascade import Step, solve

SMALL = Step("small", "s", True, 0, 0)
CLOUD = Step("cloud", "c", False, 1, 5)


@pytest.fixture
def models(monkeypatch):
    """Pretend models. Set models["s"] to a list of answers, or to an error."""
    replies = {}
    asked = []

    def fake_ask(step, question, samples):
        asked.append((step.name, samples))
        reply = replies[step.model]
        if isinstance(reply, Exception):
            raise reply
        return reply, 0.0 if step.local else 0.01

    monkeypatch.setattr(cascade, "ask", fake_ask)
    replies["asked"] = asked
    return replies


@pytest.mark.parametrize(
    ("text", "answer"),
    [
        ("5 x 2\nANSWER: 10", 10),
        ("ANSWER: $1,250.50", 1250.5),
        ("**ANSWER:** 7", 7),
        ("ANSWER: 3 no wait\nANSWER: -4", -4),
        ("It's ten.", None),
        (None, None),
    ],
)
def test_read_answer(text, answer):
    assert cascade.read_answer(text) == answer


def test_stops_at_the_small_model_when_its_answers_agree(models):
    models["s"] = [12, 12, 12]
    result = solve("q", [SMALL, CLOUD])
    assert (result.answer, result.answered_by, result.sure) == (12, "small", True)
    assert result.cost == 0


def test_moves_up_when_the_answers_disagree(models):
    models |= {"s": [12, 13, 12], "c": [14]}
    result = solve("q", [SMALL, CLOUD])
    assert (result.answer, result.answered_by) == (14, "cloud")
    assert models["asked"] == [("small", 3), ("cloud", 1)]


def test_moves_up_when_a_model_fails(models):
    models |= {"s": ConnectionError(), "c": [14]}
    result = solve("q", [SMALL, CLOUD])
    assert result.answer == 14
    assert "failed" in result.path[0]


def test_a_private_question_never_goes_to_the_cloud(models):
    models |= {"s": [12, 13, None], "c": [14]}
    result = solve("q", [SMALL, CLOUD], private=True)
    assert [name for name, _ in models["asked"]] == ["small"]
    assert result.answer == 12 and not result.sure


def test_a_private_question_fails_instead_of_falling_back_to_the_cloud(models):
    models |= {"s": ConnectionError(), "c": [14]}
    result = solve("q", [SMALL, CLOUD], private=True)
    assert result.answer is None


def test_private_text_is_not_logged(models, tmp_path, monkeypatch):
    models["s"] = [12, 12, 12]
    monkeypatch.setattr(app, "LOG_FILE", tmp_path / "log.jsonl")
    app.log(solve("Sam owes $12", [SMALL], private=True))
    text = (tmp_path / "log.jsonl").read_text()
    assert "Sam" not in text and json.loads(text)["answered_by"] == "small"
