"""The rules for a lost-and-found tag: ITEM | COLOR | PLACE | DAY."""

import make_data

ALLOWED = [
    set(words.values())
    for words in (make_data.ITEMS, make_data.COLORS, make_data.PLACES, make_data.DAYS)
]


def is_valid_tag(text: str) -> bool:
    """Is it four parts, with each part from the right list, and nothing else?"""
    parts = text.split(" | ")
    return len(parts) == 4 and all(p in ok for p, ok in zip(parts, ALLOWED, strict=True))


def score(answer: str, expected: str) -> int:
    """How many of the four parts are right. Zero if there aren't four parts."""
    parts = [part.strip() for part in answer.split("|")]
    if len(parts) != 4:
        return 0
    return sum(a == b for a, b in zip(parts, expected.split(" | "), strict=True))
