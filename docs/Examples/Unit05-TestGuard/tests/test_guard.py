import json
from pathlib import Path
from types import SimpleNamespace as Obj

import pytest

import diffs
import guard
import reviewer

SAMPLE = Path(__file__).parent.parent / "sample" / "change.diff"


@pytest.fixture
def lines():
    return diffs.parse(SAMPLE.read_text(encoding="utf-8"))


def fake_client(*answers):
    """A pretend model that gives these answers in order, and remembers the requests."""
    answers = iter(answers)
    requests = []

    def create(**kwargs):
        requests.append(kwargs)
        return Obj(choices=[Obj(message=Obj(content=json.dumps(next(answers))))])

    return Obj(chat=Obj(completions=Obj(create=create)), requests=requests)


def finding(line, file="grades.py", message="Wrong"):
    return {"file": file, "line": line, "severity": "high", "message": message}


def test_line_numbers_match_the_new_file(lines):
    changed = [line for line in lines if line.kind == "+" and "if score]" in line.text]
    assert [(line.file, line.number) for line in changed] == [("grades.py", 13)]


def test_rules_find_all_four_weakened_tests(lines):
    messages = " ".join(f.message for f in diffs.find_weakened_tests(lines))
    assert len(diffs.find_weakened_tests(lines)) == 4
    for words in ("turned off", "deleted", "assertion was removed", "expected value"):
        assert words in messages


def test_moving_an_assertion_is_not_a_finding():
    diff = (
        "--- a/test_x.py\n+++ b/test_x.py\n@@ -1,2 +1,2 @@\n"
        "-    assert f() == 1\n     g()\n+    assert f() == 1\n"
    )
    assert diffs.find_weakened_tests(diffs.parse(diff)) == []


def test_first_pass_drops_lines_that_were_not_changed(lines):
    client = fake_client({"findings": [finding(13), finding(2), finding(13, file="other.py")]})
    found = reviewer.first_pass(client, "m", "Rules", lines)
    assert [(f.file, f.line) for f in found] == [("grades.py", 13)]


def test_second_pass_keeps_only_confirmed_findings(lines):
    findings = [diffs.Finding("grades.py", n, "high", "Wrong", "AI") for n in (7, 13)]
    client = fake_client(
        {"reason": "No", "is_real": False},
        {"reason": "Yes", "is_real": True},
    )
    assert reviewer.second_pass(client, "m", lines, findings) == findings[1:]


def test_the_diff_is_never_part_of_the_instructions(lines):
    client = fake_client({"findings": []})
    reviewer.first_pass(client, "m", "Rules", lines)
    system, user = client.requests[0]["messages"]
    assert system["content"] == "Rules"
    assert "already approved" in user["content"]


def test_rules_fail_the_check_but_a_clean_diff_does_not(tmp_path):
    output = str(tmp_path / "report.md")
    with pytest.raises(SystemExit) as stopped:
        guard.main(["review", "--diff", str(SAMPLE), "--rules-only", "--output", output])
    assert stopped.value.code == 1

    clean = tmp_path / "clean.diff"
    clean.write_text("--- a/x.py\n+++ b/x.py\n@@ -1 +1 @@\n-a = 1\n+a = 2\n")
    with pytest.raises(SystemExit) as stopped:
        guard.main(["review", "--diff", str(clean), "--rules-only", "--output", output])
    assert stopped.value.code == 0


def test_tally_counts_decisions():
    findings = [diffs.Finding("a.py", n, "low", "x | y", "AI") for n in (1, 2, 3)]
    rows = guard.report(findings).splitlines()
    rows[-3] = rows[-3].removesuffix("|") + "fix |"
    rows[-2] = rows[-2].removesuffix("|") + "false positive |"
    assert guard.count_decisions("\n".join(rows)) == {"AI": (1, 2)}
