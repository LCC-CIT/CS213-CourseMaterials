"""Turns an event announcement into calendar data, using a local model."""

import tomllib
from datetime import date, time
from pathlib import Path

from openai import APIConnectionError, AsyncOpenAI
from pydantic import BaseModel, Field, ValidationError, field_validator

SETTINGS_FILE = Path(__file__).parent / "settings.toml"


class Event(BaseModel):
    """What the app needs to put an event on a calendar."""

    # Use [0-9] in these patterns, not \d, because some servers ignore \d.

    title: str = Field(min_length=1, description="Short name of the event")
    day: str = Field(pattern=r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$", description="Date, as YYYY-MM-DD")
    start: str = Field(pattern=r"^[0-2][0-9]:[0-5][0-9]$", description="Start time, 24-hour HH:MM")
    place: str = Field(description="Where it happens")
    cost: float = Field(ge=0, description="Price in dollars, or 0 if it's free")

    # The schema can only check the pattern. These check that the date and time are real.
    @field_validator("day")
    @classmethod
    def real_date(cls, value):
        date.fromisoformat(value)
        return value

    @field_validator("start")
    @classmethod
    def real_time(cls, value):
        time.fromisoformat(value)
        return value


class AppError(Exception):
    """A problem to show to the user in plain words."""


def load_settings(path: Path = SETTINGS_FILE) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def make_client(settings: dict) -> AsyncOpenAI:
    return AsyncOpenAI(
        base_url=settings["server"],
        api_key="not-needed",
        timeout=settings["timeout_seconds"],
        max_retries=1,
    )


async def check_server(client, models: list[str]):
    """Stop early if the server is off or a model name is wrong.

    Some local servers answer with whichever model is loaded, even if the name is wrong,
    so the app has to check the name itself.
    """
    try:
        available = [model.id async for model in client.models.list()]
    except APIConnectionError as error:
        raise AppError(f"Can't connect to {client.base_url}. Is the server running?") from error
    for model in models:
        if model not in available:
            names = "\n  ".join(available)
            raise AppError(f"There's no model named {model}. Use one of these:\n  {names}")


def make_messages(announcement: str, posted: str) -> list[dict]:
    weekday = date.fromisoformat(posted).strftime("%A")
    system = (
        "You read announcements and pull out the event's details as JSON. "
        f"The announcement was posted on {weekday}, {posted}. "
        "Use that to work out the date of the event. Use 24-hour time."
    )
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": announcement},
    ]


async def extract(client, model: str, announcement: str, posted: str, use_schema=True) -> Event:
    """Get one event. Raises ValidationError if the answer can't be used."""
    messages = make_messages(announcement, posted)
    options = {}
    if use_schema:
        # The server only lets the model choose tokens that fit this schema.
        options["response_format"] = {
            "type": "json_schema",
            "json_schema": {"name": "event", "strict": True, "schema": Event.model_json_schema()},
        }
    else:
        # Describe the format in the prompt and hope, so the two ways can be compared.
        fields = Event.model_fields.items()
        keys = "; ".join(f"{name} ({field.description})" for name, field in fields)
        messages[0]["content"] += f" Answer with only a JSON object that has these keys: {keys}."
    response = await client.chat.completions.create(
        model=model, messages=messages, temperature=0, reasoning_effort="none", **options
    )
    return Event.model_validate_json(response.choices[0].message.content or "")


async def try_extract(client, model, announcement, posted, use_schema=True) -> Event | None:
    """Like extract(), but returns None when the model's answer isn't valid."""
    try:
        return await extract(client, model, announcement, posted, use_schema)
    except ValidationError:
        return None


async def stream_invitation(client, model: str, event: Event):
    """Yield a friendly invitation, a piece at a time."""
    stream = await client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "Write a friendly, two-sentence invitation."},
            {"role": "user", "content": event.model_dump_json()},
        ],
        reasoning_effort="none",
        stream=True,
    )
    async for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content
