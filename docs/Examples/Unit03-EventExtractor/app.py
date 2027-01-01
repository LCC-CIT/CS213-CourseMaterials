"""Command-line app: extract one event, or test models on a set of announcements."""

import argparse
import asyncio
import csv
import sys
import time
from pathlib import Path

from pydantic import ValidationError

from extractor import (
    AppError,
    Event,
    check_server,
    extract,
    load_settings,
    make_client,
    stream_invitation,
    try_extract,
)

TEST_FILE = Path(__file__).parent / "data" / "announcements.csv"
FIELDS = ["day", "start", "cost"]  # the fields that have one right answer


def count_correct(event: Event, expected: dict) -> int:
    """How many of the fields match the expected values."""
    right = [event.day == expected["day"], event.start == expected["start"]]
    right.append(event.cost == float(expected["cost"]))
    return sum(right)


async def run_test_set(client, model, rows, at_once, use_schema):
    """Send every announcement to a model, a few at a time."""
    limit = asyncio.Semaphore(at_once)

    async def one(row):
        async with limit:
            return await try_extract(client, model, row["text"], row["posted"], use_schema)

    start = time.perf_counter()
    events = await asyncio.gather(*(one(row) for row in rows))
    return events, time.perf_counter() - start


async def compare(client, args, settings):
    """Print a table of valid answers, accuracy, and time for each model."""
    models = args.models or [settings["model"]]
    await check_server(client, models)
    with open(args.file, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    print(f"{'Model':<28} {'Output':<8} {'Valid':>7} {'Fields right':>13} {'Seconds':>8}")
    for model in models:
        await try_extract(client, model, rows[0]["text"], rows[0]["posted"])  # Load the model.
        for use_schema in (False, True):
            events, seconds = await run_test_set(client, model, rows, args.at_once, use_schema)
            valid = sum(event is not None for event in events)
            right = sum(
                count_correct(event, row)
                for event, row in zip(events, rows, strict=True)
                if event is not None
            )
            total = len(rows) * len(FIELDS)
            label = "schema" if use_schema else "prompt"
            print(
                f"{model:<28} {label:<8} {valid:>3}/{len(rows):<3} {right:>8}/{total:<4} "
                f"{seconds:>8.1f}"
            )


async def add(client, args, settings):
    """Extract one event, print it, and stream an invitation."""
    model = settings["model"]
    await check_server(client, [model])
    try:
        event = await extract(client, model, args.text, args.posted)
    except ValidationError as error:
        raise AppError(f"The model's answer wasn't a usable event:\n{error}") from error
    print(event.model_dump_json(indent=2), "\n")
    async for piece in stream_invitation(client, model, event):
        print(piece, end="", flush=True)
    print()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)

    one = commands.add_parser("add", help="extract one event and write an invitation")
    one.add_argument("text", help="the announcement")
    one.add_argument("--posted", default=time.strftime("%Y-%m-%d"), help="YYYY-MM-DD")
    one.set_defaults(run=add)

    many = commands.add_parser("compare", help="test one or more models on the test set")
    many.add_argument("models", nargs="*", help="model names (default: the one in settings.toml)")
    many.add_argument("--at-once", type=int, default=1, help="how many requests to send at once")
    many.add_argument("--file", type=Path, default=TEST_FILE)
    many.set_defaults(run=compare)

    args = parser.parse_args(argv)
    settings = load_settings()
    try:
        asyncio.run(args.run(make_client(settings), args, settings))
    except AppError as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
