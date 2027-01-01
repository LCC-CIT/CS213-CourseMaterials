from types import SimpleNamespace as Obj

import pytest

import model_fit


def test_size_matches_the_example_in_the_notes():
    assert model_fit.model_size_gb(8, 4.9) == pytest.approx(4.9)


def test_a_model_fits_in_half_of_the_ram():
    assert model_fit.fits(4.9, ram_gb=16)
    assert not model_fit.fits(4.9, ram_gb=8)


def test_speed_limit_matches_the_example_in_the_notes():
    assert model_fit.max_tokens_per_second(5, 100) == 20


def chunk(text=None, usage=None):
    choices = [] if text is None else [Obj(delta=Obj(content=text))]
    return Obj(choices=choices, usage=usage)


def fake_client(chunks):
    create = lambda **kwargs: iter(chunks)  # noqa: E731
    return Obj(chat=Obj(completions=Obj(create=create)))


def test_measure_separates_waiting_from_writing():
    chunks = [chunk(""), chunk("Hi"), chunk(" there"), chunk("!")]
    chunks.append(chunk(usage=Obj(completion_tokens=3)))
    times = iter([0.0, 2.0, 2.5, 3.0])  # start, then one time for each piece of text
    result = model_fit.measure(fake_client(chunks), "m", clock=lambda: next(times))
    assert result.first_token_seconds == 2.0
    assert result.tokens_per_second == 2.0  # two more tokens in one second


def test_measure_rejects_an_empty_answer():
    with pytest.raises(ValueError):
        model_fit.measure(fake_client([chunk("")]), "m")
