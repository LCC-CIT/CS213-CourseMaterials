"""The teacher: a local LLM that decides whether a post needs a reply from the instructor."""

import json
import sys
import tomllib
from pathlib import Path
from typing import Literal

from openai import APIConnectionError, OpenAI
from pydantic import BaseModel, ValidationError

HERE = Path(__file__).parent
POSTS = HERE / "data" / "posts.jsonl"
LABELS = HERE / "data" / "teacher_labels.jsonl"

RULE = (
    "You sort posts on a college class forum for the instructor. "
    "Choose {first} if the post {first_rule}. Choose {second} if the post {second_rule}."
)
REPLY = "asks the instructor for something, or reports a problem that the instructor should fix"
SKIP = "shares something, thanks someone, chats with classmates, or says a problem is solved"

# Two ways to ask the same thing, with the choices in a different order. If the answer
# changes, the teacher isn't sure.
REPLY_FIRST = RULE.format(first="reply", first_rule=REPLY, second="skip", second_rule=SKIP)
SKIP_FIRST = RULE.format(first="skip", first_rule=SKIP, second="reply", second_rule=REPLY)


class Answer(BaseModel):
    decision: Literal["reply", "skip"]


class Teacher:
    def __init__(self, server: str, model: str):
        self.client = OpenAI(base_url=server, api_key="not-needed")
        self.model = model

    def ask(self, instructions: str, post: str) -> bool:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": instructions},
                {"role": "user", "content": post},
            ],
            temperature=0,
            max_tokens=1000,  # Leave room, because some servers ignore the next setting.
            reasoning_effort="none",
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "answer",
                    "strict": True,
                    "schema": Answer.model_json_schema(),
                },
            },
        )
        answer = Answer.model_validate_json(response.choices[0].message.content or "")
        return answer.decision == "reply"

    def needs_reply(self, post: str) -> bool:
        return self.ask(REPLY_FIRST, post)

    def label(self, post: str) -> bool | None:
        """True or False, or None if the teacher's two answers don't match."""
        first = self.ask(REPLY_FIRST, post)
        second = self.ask(SKIP_FIRST, post)
        return first if first == second else None


def load_teacher() -> Teacher:
    settings = tomllib.loads((HERE / "settings.toml").read_text(encoding="utf-8"))
    return Teacher(settings["server"], settings["teacher"])


def read_lines(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as file:
        return [json.loads(line) for line in file]


def main():
    teacher = load_teacher()
    posts = read_lines(POSTS)
    kept = []
    try:
        for number, item in enumerate(posts, start=1):
            label = teacher.label(item["post"])
            if label is not None:
                kept.append({"post": item["post"], "needs_reply": label})
            print(f"\r{number} of {len(posts)} posts, {len(kept)} kept", end="", flush=True)
    except APIConnectionError:
        sys.exit("Can't connect to the server. Is it running?")
    except ValidationError as error:
        # Stop, so that a setup problem doesn't look like a teacher who's never sure.
        sys.exit(f"\nThe teacher's answer wasn't usable:\n{error}")
    with open(LABELS, "w", encoding="utf-8", newline="\n") as file:
        for item in kept:
            file.write(json.dumps(item) + "\n")
    yes = sum(item["needs_reply"] for item in kept)
    print(f"\nSaved {len(kept)} labels from {teacher.model}. {yes} posts need a reply.")


if __name__ == "__main__":
    main()
