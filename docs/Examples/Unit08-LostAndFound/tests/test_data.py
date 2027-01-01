"""These tests check the data, which is where most fine-tuning mistakes are. They don't train."""

import json
import random
from pathlib import Path

import pytest

import make_data
from tags import is_valid_tag, score

DATA = Path(__file__).parent.parent / "data"


def load(name):
    with open(DATA / name, encoding="utf-8") as file:
        return [json.loads(line) for line in file]


@pytest.mark.parametrize("name", ["train.jsonl", "valid.jsonl", "test.jsonl"])
def test_every_answer_is_a_valid_tag(name):
    for example in load(name):
        assert is_valid_tag(example["completion"][0]["content"])


def test_no_message_is_in_two_sets():
    names = ["train.jsonl", "valid.jsonl", "test.jsonl"]
    messages = [e["prompt"][0]["content"] for name in names for e in load(name)]
    assert len(messages) == len(set(messages))


def test_training_data_covers_every_word():
    text = " ".join(e["completion"][0]["content"] for e in load("train.jsonl"))
    for words in (make_data.ITEMS, make_data.COLORS, make_data.PLACES, make_data.DAYS):
        assert all(tag in text for tag in words.values())


def test_the_same_seed_makes_the_same_data():
    first, second = (make_data.random_example(random.Random(5)) for _ in range(2))
    assert first == second


def test_score_counts_parts():
    assert score("KEYS | RED | GYM | MON", "KEYS | RED | LAB | MON") == 3
    assert score("The keys are red.", "KEYS | RED | LAB | MON") == 0
