"""Load and save assignments in a JSON file."""

import json
from datetime import datetime
from pathlib import Path

from .models import Assignment

DEFAULT_FILE = Path.home() / ".study_planner.json"


def load(path: Path = DEFAULT_FILE) -> list[Assignment]:
    """Read all assignments from the file. A missing file means no assignments yet."""
    if not path.exists():
        return []
    with open(path) as file:
        data = json.load(file)
    return [Assignment.from_dict(item) for item in data["assignments"]]


def save(assignments: list[Assignment], path: Path = DEFAULT_FILE) -> None:
    """Write all assignments to the file, replacing what was there."""
    data = {"assignments": [a.to_dict() for a in assignments]}
    with open(path, "w") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def parse_date(text: str):
    """Turn text like 2027-01-14 or 1/14/2027 into a date."""
    for fmt in ("%Y-%m-%d", "%m/%d/%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            pass
    raise ValueError(f"Can't read the date {text!r}. Use YYYY-MM-DD or MM/DD/YYYY.")
