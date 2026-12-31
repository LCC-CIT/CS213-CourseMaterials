from datetime import date, datetime

from study_planner import planner
from study_planner.models import Assignment


def make(title, due, done=False, points=10, course="CS 213"):
    return Assignment(title, course, due, points, done)


def test_due_this_week_includes_next_seven_days_in_order():
    today = date(2027, 1, 11)
    items = [
        make("B", date(2027, 1, 15)),
        make("A", date(2027, 1, 12)),
        make("Later", date(2027, 1, 30)),
    ]
    assert [a.title for a in planner.due_this_week(items, today)] == ["A", "B"]


def test_overdue_lists_past_assignments_that_are_not_done():
    now = datetime(2027, 1, 20, 9, 0)
    items = [make("Late", date(2027, 1, 18)), make("Done", date(2027, 1, 18), done=True)]
    assert [a.title for a in planner.overdue(items, now)] == ["Late"]


def test_by_course_groups_assignments():
    items = [
        make("A", date(2027, 1, 12), course="CS 213"),
        make("B", date(2027, 1, 12), course="CS 246"),
    ]
    groups = planner.by_course(items)
    assert sorted(groups) == ["CS 213", "CS 246"]
