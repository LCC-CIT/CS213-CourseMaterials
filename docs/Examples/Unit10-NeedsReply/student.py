"""The student: a tiny decision model that learns to copy the teacher's decisions.

It can't write text or explain itself. It gives one number: the probability that a post
needs a reply.
"""

from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

from teacher import LABELS, read_lines

MODEL_FILE = Path(__file__).parent / "student.joblib"


def train(labels: list[dict]):
    """Words and word pairs go in, and a probability comes out."""
    student = make_pipeline(
        TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, token_pattern=r"[a-zA-Z']+|[?!]"),
        LogisticRegression(alpha=0.1, class_weight="balanced"),
    )
    student.fit([item["post"] for item in labels], [item["needs_reply"] for item in labels])
    return student


def probabilities(student, posts: list[str]) -> list[float]:
    """The probability that each post needs a reply."""
    yes = list(student.classes_).index(True)
    return [float(row[yes]) for row in student.predict_proba(posts)]


def decide(probability: float, sure=0.75) -> str:
    """Decide only when the student is sure. Anything else goes to the teacher or a person."""
    if probability >= sure:
        return "reply"
    if probability <= 1 - sure:
        return "skip"
    return "ask"


def main():
    labels = read_lines(LABELS)
    joblib.dump(train(labels), MODEL_FILE)
    size = MODEL_FILE.stat().st_size / 1024
    print(f"Trained on {len(labels)} of the teacher's labels. The student is {size:.0f} KB.")


if __name__ == "__main__":
    main()
