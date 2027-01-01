import asyncio
from types import SimpleNamespace as Obj

import pytest
from pydantic import ValidationError

import app
import extractor
from extractor import Event

GOOD = '{"title": "Chess", "day": "2027-01-15", "start": "15:30", "place": "Lounge", "cost": 0}'


class FakeCompletions:
    """Stands in for the server: returns the same text and remembers the request."""

    def __init__(self, text):
        self.text = text

    async def create(self, **kwargs):
        self.request = kwargs
        return Obj(choices=[Obj(message=Obj(content=self.text))])


def fake_client(text):
    return Obj(chat=Obj(completions=FakeCompletions(text)))


def run_extract(client, **kwargs):
    return asyncio.run(extractor.extract(client, "m", "Chess Friday", "2027-01-11", **kwargs))


def test_extract_returns_an_event():
    assert run_extract(fake_client(GOOD)).start == "15:30"


def test_extract_sends_the_schema_only_when_asked():
    client = fake_client(GOOD)
    run_extract(client)
    sent = client.chat.completions.request["response_format"]["json_schema"]["schema"]
    assert sent == Event.model_json_schema()
    run_extract(client, use_schema=False)
    assert "response_format" not in client.chat.completions.request


def test_the_prompt_says_which_day_it_was_posted():
    messages = extractor.make_messages("Chess Friday", "2027-01-11")
    assert "Monday, 2027-01-11" in messages[0]["content"]


@pytest.mark.parametrize("bad", ["Sure! " + GOOD, GOOD.replace("01-15", "02-30"), ""])
def test_unusable_answers_are_rejected(bad):
    with pytest.raises(ValidationError):
        run_extract(fake_client(bad))


def test_count_correct():
    event = Event.model_validate_json(GOOD)
    assert app.count_correct(event, {"day": "2027-01-15", "start": "15:30", "cost": "0"}) == 3
    assert app.count_correct(event, {"day": "2027-01-16", "start": "15:30", "cost": "5"}) == 1


def test_only_so_many_requests_run_at_once(monkeypatch):
    running = most = 0

    async def slow(*args):
        nonlocal running, most
        running += 1
        most = max(most, running)
        await asyncio.sleep(0.01)
        running -= 1

    monkeypatch.setattr(app, "try_extract", slow)
    rows = [{"text": "x", "posted": "2027-01-11"}] * 6
    asyncio.run(app.run_test_set(None, "m", rows, at_once=2, use_schema=True))
    assert most == 2


def test_wrong_model_name_lists_the_right_ones():
    async def names():
        yield Obj(id="real-model")

    client = Obj(models=Obj(list=names))
    with pytest.raises(extractor.AppError, match="real-model"):
        asyncio.run(extractor.check_server(client, ["wrong"]))
