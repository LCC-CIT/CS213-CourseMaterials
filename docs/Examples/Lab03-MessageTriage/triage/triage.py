"""Asks the model to sort a help desk message, and reads its answer."""

import json

from . import llm

CATEGORIES = ["account", "billing", "bug", "how-to", "other"]
PRIORITIES = ["low", "medium", "high"]

SYSTEM_PROMPT = f"""You sort messages sent to a college computer lab's help desk.
For each message, choose one category from {CATEGORIES} and one priority from {PRIORITIES}.
Write a summary of 15 words or fewer.
Answer with only a JSON object like this:
{{"category": "bug", "priority": "high", "summary": "Lab computers can't print"}}"""


def parse_answer(text: str) -> dict:
    """Pull the JSON object out of the model's answer, and check it."""
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError(f"No JSON in the answer: {text!r}")
    result = json.loads(text[start : end + 1])
    if result.get("category") not in CATEGORIES:
        raise ValueError(f"Unknown category: {result.get('category')!r}")
    if result.get("priority") not in PRIORITIES:
        raise ValueError(f"Unknown priority: {result.get('priority')!r}")
    return result


def triage(client, message: str) -> dict:
    """Sort one message. Raises ValueError if the answer can't be used."""
    answer = llm.ask(client, SYSTEM_PROMPT, message)
    return parse_answer(answer)
