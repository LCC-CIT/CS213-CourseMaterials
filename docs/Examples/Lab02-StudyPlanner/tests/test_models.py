from datetime import date

from study_planner.models import Assignment


def test_round_trip_through_dict():
    original = Assignment("Lab 2", "CS 213", date(2027, 1, 21), 40, False, ["lab"])
    assert Assignment.from_dict(original.to_dict()) == original
