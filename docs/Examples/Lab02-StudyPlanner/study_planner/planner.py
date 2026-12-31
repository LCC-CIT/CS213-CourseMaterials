"""The planner's logic: which assignments are due, late, or worth the most."""

from datetime import date, datetime, timedelta

from .models import Assignment


def due_this_week(assignments: list[Assignment], today: date | None = None) -> list[Assignment]:
    """Assignments due in the next 7 days, soonest first."""
    today = today or date.today()
    end = today + timedelta(days=7)
    soon = [a for a in assignments if today <= a.due <= end]
    return sorted(soon, key=lambda a: a.due)


def overdue(assignments: list[Assignment], now: datetime | None = None) -> list[Assignment]:
    """Assignments whose due date has passed and that aren't done."""
    now = now or datetime.now()
    late = []
    for a in assignments:
        due_time = datetime(a.due.year, a.due.month, a.due.day)
        if due_time < now and not a.done:
            late.append(a)
    return late


def by_course(assignments: list[Assignment]) -> dict[str, list[Assignment]]:
    """Group assignments by course name."""
    groups: dict[str, list[Assignment]] = {}
    for a in assignments:
        groups.setdefault(a.course, []).append(a)
    return groups


def points_remaining(assignments: list[Assignment]) -> int:
    """Total points for assignments that aren't done."""
    return sum(a.points for a in assignments)
