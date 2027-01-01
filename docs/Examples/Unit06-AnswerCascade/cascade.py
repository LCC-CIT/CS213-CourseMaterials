"""A cascade: try a small model first, and move up when its answers don't agree.

A rule-based router looks at the question and guesses which model it needs. A cascade
looks at the answers instead.
"""

import re
import time
from collections import Counter
from dataclasses import asdict, dataclass, field

import litellm

SYSTEM_PROMPT = (
    "Solve the problem. Work it out in a few short steps. "
    "Then write the final answer on the last line, as: ANSWER: number"
)


@dataclass
class Step:
    """One model in the cascade."""

    name: str
    model: str
    local: bool
    input_price: float
    output_price: float
    server: str | None = None


@dataclass
class Result:
    """What happened to one question. This is what gets logged."""

    question: str
    private: bool
    answer: float | None = None
    answered_by: str | None = None
    sure: bool = False
    seconds: float = 0.0
    cost: float = 0.0
    path: list[str] = field(default_factory=list)  # what each step did

    def to_log(self) -> dict:
        entry = asdict(self)
        if self.private:
            entry["question"] = "(private)"  # Don't copy private text into a log file.
        return entry


def read_answer(text: str) -> float | None:
    """The number after the last ANSWER:, or None if there isn't one."""
    found = re.findall(r"ANSWER:\W*?(-?[\d,]*\.?\d+)", text or "", flags=re.IGNORECASE)
    return float(found[-1].replace(",", "")) if found else None


def ask(step: Step, question: str, samples: int) -> tuple[list[float | None], float]:
    """Ask one model the question several times. Returns its answers and the cost."""
    options = {"api_base": step.server, "api_key": "not-needed"} if step.local else {}
    answers, cost = [], 0.0
    for _ in range(samples):
        response = litellm.completion(
            model=step.model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": question},
            ],
            temperature=0.7,  # Above 0, so that an unsure model gives different answers.
            max_tokens=2000,  # Enough for a model that reasons first, but not forever.
            timeout=120,
            **options,
        )
        answers.append(read_answer(response.choices[0].message.content))
        cost += response.usage.prompt_tokens * step.input_price / 1_000_000
        cost += response.usage.completion_tokens * step.output_price / 1_000_000
    return answers, cost


def most_common(answers: list[float | None]) -> tuple[float | None, int]:
    """The answer given most often, and how many times it was given."""
    usable = [answer for answer in answers if answer is not None]
    return Counter(usable).most_common(1)[0] if usable else (None, 0)


def solve(question: str, steps: list[Step], samples=3, agree=3, private=False) -> Result:
    """Move up through the steps until a model's answers agree."""
    result = Result(question, private)
    start = time.perf_counter()
    for step in steps:
        if private and not step.local:
            # The privacy rule comes first, even if that means there's no good answer.
            result.path.append(f"{step.name}: skipped, private")
            continue
        try:
            # Asking a cloud model once is enough. It's the last step, and it costs money.
            answers, cost = ask(step, question, samples if step.local else 1)
        except Exception as error:  # LiteLLM has many kinds of errors. They all mean "move on".
            result.path.append(f"{step.name}: failed, {type(error).__name__}")
            continue
        result.cost += cost
        answer, votes = most_common(answers)
        result.path.append(f"{step.name}: {votes} of {len(answers)} agree on {answer}")
        if answer is not None:
            result.answer, result.answered_by = answer, step.name
            result.sure = votes >= min(agree, len(answers))
            if result.sure:
                break
    result.seconds = round(time.perf_counter() - start, 2)
    return result
