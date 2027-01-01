import pytest

from student import decide, probabilities, train
from teacher import LABELS, POSTS, REPLY_FIRST, SKIP_FIRST, Teacher, read_lines

LABELED = [
    {"post": "Can you fix the broken link?", "needs_reply": True},
    {"post": "Can you reopen the quiz?", "needs_reply": True},
    {"post": "Thanks, it works now.", "needs_reply": False},
    {"post": "Thanks for the notes!", "needs_reply": False},
]


@pytest.mark.parametrize(
    ("first", "second", "label"),
    [(True, True, True), (False, False, False), (True, False, None), (False, True, None)],
)
def test_answers_that_do_not_match_are_dropped(monkeypatch, first, second, label):
    teacher = Teacher("http://127.0.0.1:1", "m")
    answers = {REPLY_FIRST: first, SKIP_FIRST: second}
    monkeypatch.setattr(teacher, "ask", lambda instructions, _: answers[instructions])
    assert teacher.label("Hi") is label


def test_student_learns_from_the_labels():
    student = train(LABELED)
    asks, thanks = probabilities(student, ["Can you fix the quiz?", "Thanks for the link!"])
    assert thanks < 0.5 < asks


@pytest.mark.parametrize(("p", "decision"), [(0.9, "reply"), (0.1, "skip"), (0.6, "ask")])
def test_unsure_posts_are_handed_off(p, decision):
    assert decide(p) == decision


def test_test_posts_are_not_in_the_training_posts():
    test_posts = {item["post"] for item in read_lines(POSTS.parent / "test.jsonl")}
    assert not test_posts & {item["post"] for item in read_lines(POSTS)}


def test_saved_labels_are_for_real_posts():
    posts = {item["post"] for item in read_lines(POSTS)}
    assert {item["post"] for item in read_lines(LABELS)} <= posts
