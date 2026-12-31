"""Command-line interface for the study planner."""

import argparse
from datetime import datetime
from pathlib import Path

from . import planner, storage
from .models import Assignment


def format_assignment(a: Assignment) -> str:
    check = "x" if a.done else " "
    return f"[{check}] {a.due:%a %b %d}  {a.course:<8} {a.title} ({a.points} pts)"


def cmd_add(args, assignments):
    try:
        due = datetime.strptime(args.due, "%Y-%m-%d").date()
    except ValueError:
        due = datetime.strptime(args.due, "%m/%d/%Y").date()
    assignments.append(Assignment(args.title, args.course, due, args.points))
    print(f"Added {args.title}.")
    return True


def cmd_list(args, assignments):
    for a in sorted(assignments, key=lambda a: a.due):
        print(format_assignment(a))
    return False


def cmd_week(args, assignments):
    soon = planner.due_this_week(assignments)
    if not soon:
        print("Nothing due this week.")
    for a in soon:
        print(format_assignment(a))
    return False


def cmd_late(args, assignments):
    for a in planner.overdue(assignments):
        print("LATE " + format_assignment(a))
    return False


def cmd_summary(args, assignments):
    for course, items in planner.by_course(assignments).items():
        print(f"{course}: {len(items)} assignments")
    print(f"Points remaining: {planner.points_remaining(assignments)}")
    return False


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="planner", description="Keep track of assignments.")
    parser.add_argument("--file", type=Path, default=storage.DEFAULT_FILE, help="data file")
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="add an assignment")
    add.add_argument("title")
    add.add_argument("course")
    add.add_argument("due", help="YYYY-MM-DD or MM/DD/YYYY")
    add.add_argument("--points", type=int, default=0)
    add.set_defaults(func=cmd_add)

    sub.add_parser("list", help="list all assignments").set_defaults(func=cmd_list)
    sub.add_parser("week", help="assignments due in the next 7 days").set_defaults(func=cmd_week)
    sub.add_parser("late", help="assignments that are past due").set_defaults(func=cmd_late)
    sub.add_parser("summary", help="counts by course").set_defaults(func=cmd_summary)
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    assignments = storage.load(args.file)
    changed = args.func(args, assignments)
    if changed:
        storage.save(assignments, args.file)


if __name__ == "__main__":
    main()
