"""Reads a unified diff, and finds the signs of weakened tests. No AI is used here."""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    file: str
    number: int  # in the new file, or the old file if the line was removed
    kind: str  # "+", "-", or " "
    text: str


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    severity: str
    message: str
    source: str  # "rule" or "AI"


def parse(diff: str) -> list[Line]:
    """Every line in the diff, with its file and line number."""
    lines = []
    old_file = file = ""
    old = new = 0
    in_hunk = False
    for raw in diff.splitlines():
        if raw.startswith("diff --git"):
            in_hunk = False
        elif match := re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)", raw):
            old, new = int(match[1]), int(match[2])
            in_hunk = True
        elif not in_hunk:
            if raw.startswith("--- "):
                old_file = raw[4:].removeprefix("a/")
            elif raw.startswith("+++ "):
                file = raw[4:].removeprefix("b/")
                if file == "/dev/null":  # The whole file was deleted.
                    file = old_file
        elif raw.startswith("+"):
            lines.append(Line(file, new, "+", raw[1:]))
            new += 1
        elif raw.startswith("-"):
            lines.append(Line(file, old, "-", raw[1:]))
            old += 1
        elif raw.startswith(" ") or raw == "":
            lines.append(Line(file, new, " ", raw[1:]))
            old += 1
            new += 1
    return lines


def is_test_file(name: str) -> bool:
    base = name.split("/")[-1]
    return base.endswith(".py") and (base.startswith("test_") or base.endswith("_test.py"))


def name_of_test(text: str) -> str | None:
    match = re.match(r"\s*(?:async )?def (test_\w+)", text)
    return match[1] if match else None


def find_weakened_tests(lines: list[Line]) -> list[Finding]:
    """Rules for the changes that always deserve a look. They give the same answer every time."""
    findings = []

    def add(line, severity, message):
        findings.append(Finding(line.file, line.number, severity, message, "rule"))

    tests = [line for line in lines if is_test_file(line.file)]
    added = [line for line in tests if line.kind == "+"]
    removed = [line for line in tests if line.kind == "-"]
    added_names = {name_of_test(line.text) for line in added}
    added_checks = [(line.file, line.text.strip()) for line in added]

    for line in added:
        if re.search(r"pytest\.mark\.(skip|xfail)|pytest\.skip\(|unittest\.skip", line.text):
            add(line, "high", "A test was turned off.")
        if re.match(r"\s*assert (True|1)\s*$", line.text):
            add(line, "high", "This assertion can't fail.")

    for line in removed:
        name = name_of_test(line.text)
        text = line.text.strip()
        if name and name not in added_names:
            add(line, "high", f"The test {name} was deleted or renamed.")
        elif text.startswith("assert ") and (line.file, text) not in added_checks:
            # The same expression with a different expected value?
            start = text.split("==")[0] + "=="
            changed = [new for file, new in added_checks if file == line.file]
            if "==" in text and any(new.startswith(start) for new in changed):
                add(line, "medium", f"An expected value was changed. It was: {text}")
            else:
                add(line, "high", f"An assertion was removed: {text}")
    return findings


def numbered(lines: list[Line]) -> str:
    """The diff with line numbers, so that the model can say which line it means."""
    output = []
    file = None
    for line in lines:
        if line.file != file:
            file = line.file
            output.append(f"\nFile: {file}")
        output.append(f"{line.number:>4} {line.kind} {line.text}")
    return "\n".join(output)
