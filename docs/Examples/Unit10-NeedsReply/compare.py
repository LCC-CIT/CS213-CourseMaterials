"""Compare the student with its teacher on posts that a person labeled."""

import argparse
import time
from pathlib import Path

import joblib
from openai import APIConnectionError

from student import MODEL_FILE, decide, probabilities
from teacher import load_teacher, read_lines

TEST = Path(__file__).parent / "data" / "test.jsonl"


def show(label, guesses, truth, seconds):
    right = sum(g == t for g, t in zip(guesses, truth, strict=True))
    each = 1000 * seconds / len(truth)
    print(f"{label:<10} {right:>3}/{len(truth)} right {each:>9.2f} ms for each post")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--student-only", action="store_true", help="don't use the server")
    args = parser.parse_args()

    tests = read_lines(TEST)
    posts = [item["post"] for item in tests]
    truth = [item["needs_reply"] for item in tests]
    student = joblib.load(MODEL_FILE)  # Only load a .joblib file that you made yourself.

    start = time.perf_counter()
    scores = probabilities(student, posts)
    show("Student", [score >= 0.5 for score in scores], truth, time.perf_counter() - start)
    if not args.student_only:
        teacher = load_teacher()
        try:
            teacher.needs_reply("Hello!")  # Load the model before timing it.
            start = time.perf_counter()
            guesses = [teacher.needs_reply(post) for post in posts]
            show("Teacher", guesses, truth, time.perf_counter() - start)
        except APIConnectionError:
            print("Teacher    skipped, because the server isn't running")

    print("\nThe student's decisions, when it has to be at least 75% sure:")
    for score, post, answer in sorted(zip(scores, posts, truth, strict=True), reverse=True):
        decision = decide(score)
        wrong = {"reply": not answer, "skip": answer, "ask": False}[decision]
        print(f"  {score:>4.0%} {decision:<6} {'WRONG' if wrong else '':<6} {post}")


if __name__ == "__main__":
    main()
