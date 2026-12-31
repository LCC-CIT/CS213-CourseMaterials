"""Data classes for the study planner."""

from dataclasses import dataclass, field
from datetime import date


@dataclass
class Assignment:
    """One assignment for one course."""

    title: str
    course: str
    due: date
    points: int = 0
    done: bool = False
    tags: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "course": self.course,
            "due": self.due.isoformat(),
            "points": self.points,
            "done": self.done,
            "tags": list(self.tags),
        }

    @staticmethod
    def from_dict(data: dict) -> "Assignment":
        return Assignment(
            title=data["title"],
            course=data["course"],
            due=date.fromisoformat(data["due"]),
            points=data.get("points", 0),
            done=data.get("done", False),
            tags=data.get("tags", []),
        )
