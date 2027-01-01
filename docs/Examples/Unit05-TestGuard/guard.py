"""Review a diff in layers: rules first, then a local model, then you."""

import argparse
import subprocess
import sys
import tomllib
from pathlib import Path

from openai import APIConnectionError, OpenAI
from pydantic import ValidationError

import diffs
import reviewer

HERE = Path(__file__).parent
ORDER = ["high", "medium", "low"]
REAL = ["fix", "low value"]  # decisions that mean the finding was right
DECISIONS = [*REAL, "false positive", "outside"]


def git(repo: Path, *arguments: str) -> str:
    command = ["git", "-C", str(repo), *arguments]
    return subprocess.run(command, capture_output=True, encoding="utf-8", check=True).stdout


def report(findings: list[diffs.Finding]) -> str:
    """A Markdown table with an empty column for a person's decisions."""
    rows = [
        "# Review",
        "",
        f"Fill in the last column with one of these: {', '.join(DECISIONS)}.",
        "",
        "| Found by | Severity | Where | Finding | Decision |",
        "| --- | --- | --- | --- | --- |",
    ]
    for f in sorted(findings, key=lambda f: ORDER.index(f.severity)):
        message = f.message.replace("|", "\\|").replace("\n", " ")
        rows.append(f"| {f.source} | {f.severity} | {f.file}:{f.line} | {message} | |")
    return "\n".join(rows) + "\n"


def count_decisions(text: str) -> dict[str, tuple[int, int]]:
    """For each source, how many findings were real, and how many have a decision."""
    counts = {}
    for row in text.splitlines():
        cells = [cell.strip() for cell in row.replace("\\|", "/").strip("|").split("|")]
        if len(cells) == 5 and cells[0] in ("rule", "AI") and cells[4] in DECISIONS:
            real, total = counts.get(cells[0], (0, 0))
            counts[cells[0]] = (real + (cells[4] in REAL), total + 1)
    return counts


def review(args):
    if args.diff:
        diff = args.diff.read_text(encoding="utf-8")
        instructions = (HERE / "REVIEW.md").read_text(encoding="utf-8")
    else:
        diff = git(args.repo, "diff", f"{args.base}...HEAD")
        # Read the instructions from the base branch. A branch can't change its own review.
        instructions = git(args.repo, "show", f"{args.base}:REVIEW.md")
    lines = diffs.parse(diff)
    if not lines:
        sys.exit("There are no changes to review.")

    rules = diffs.find_weakened_tests(lines)
    print(f"Rules: {len(rules)} findings")
    ai = []
    if not args.rules_only:
        settings = tomllib.loads((HERE / "settings.toml").read_text(encoding="utf-8"))
        client = OpenAI(base_url=args.server or settings["server"], api_key="not-needed")
        model = args.model or settings["model"]
        try:
            first = reviewer.first_pass(client, model, instructions, lines)
            ai = reviewer.second_pass(client, model, lines, first)
            print(f"AI: {len(first)} findings, and {len(ai)} left after the second pass")
        except APIConnectionError:
            print("AI: skipped, because the server isn't running")
        except ValidationError:
            print("AI: skipped, because the model's answer wasn't usable")

    args.output.write_text(report(rules + ai), encoding="utf-8")
    print(f"Saved {args.output}. Now it's your turn: decide about each finding.")
    # Only the rules can fail an automated check. The AI comments, and a person approves.
    sys.exit(1 if rules else 0)


def tally(args):
    for source, (real, total) in count_decisions(args.report.read_text(encoding="utf-8")).items():
        print(f"{source}: {real} of {total} findings were real ({100 * real / total:.0f}%)")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)

    look = commands.add_parser("review", help="review a branch, or a saved diff")
    what = look.add_mutually_exclusive_group(required=True)
    what.add_argument("--repo", type=Path, help="a git repository, with the branch checked out")
    what.add_argument("--diff", type=Path, help="a file made by git diff")
    look.add_argument("--base", default="main", help="the branch to compare with")
    look.add_argument("--rules-only", action="store_true", help="don't use a model")
    look.add_argument("--model", help="use this model, not the one in settings.toml")
    look.add_argument("--server", help="use this server, not the one in settings.toml")
    look.add_argument("--output", type=Path, default=Path("report.md"))
    look.set_defaults(run=review)

    count = commands.add_parser("tally", help="count your decisions in a report")
    count.add_argument("report", type=Path, nargs="?", default=Path("report.md"))
    count.set_defaults(run=tally)

    args = parser.parse_args(argv)
    args.run(args)


if __name__ == "__main__":
    main()
