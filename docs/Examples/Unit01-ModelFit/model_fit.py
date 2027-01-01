"""Predict whether a model will fit on a computer and how fast it can run, then measure it."""

import argparse
import sys
import time
from dataclasses import dataclass

from openai import APIConnectionError, OpenAI

SERVER = "http://127.0.0.1:1234/v1"  # LM Studio. Jan uses port 1337.

# Approximate bits per parameter, from the week 1 lecture notes.
BITS = {"F16": 16, "Q8_0": 8.5, "Q4_K_M": 4.9, "Q2_K": 3.2}

PROMPT = "Explain what a computer's memory does, in about 100 words."


def model_size_gb(billions: float, bits: float) -> float:
    """Size in GB = billions of parameters x bits per parameter / 8."""
    return billions * bits / 8


def fits(size_gb: float, ram_gb: float) -> bool:
    """Rule of thumb: the model file should be no bigger than about half of the RAM."""
    return size_gb <= ram_gb / 2


def max_tokens_per_second(size_gb: float, memory_gb_per_second: float) -> float:
    """The engine reads nearly all the weights for each token, so memory speed is the limit."""
    return memory_gb_per_second / size_gb


@dataclass
class Measurement:
    first_token_seconds: float  # how long until the first text arrived
    tokens: int
    writing_seconds: float  # how long it took to write the rest

    @property
    def tokens_per_second(self) -> float:
        # The first token's time includes loading the model and reading the prompt.
        if self.tokens < 2 or self.writing_seconds <= 0:
            return 0.0
        return (self.tokens - 1) / self.writing_seconds


def measure(client, model: str, prompt: str = PROMPT, clock=time.perf_counter) -> Measurement:
    """Stream one answer from the model and time it."""
    start = clock()
    first = last = None
    pieces = 0
    reported_tokens = None
    stream = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        reasoning_effort="none",  # LM Studio's way to turn reasoning off
        stream=True,
        stream_options={"include_usage": True},
    )
    for chunk in stream:
        if chunk.usage:
            reported_tokens = chunk.usage.completion_tokens
        if chunk.choices and chunk.choices[0].delta.content:
            last = clock()
            first = first or last
            pieces += 1
    if first is None:
        raise ValueError("The model sent back an empty answer.")
    # A chunk is usually one token, so count chunks if the server doesn't report tokens.
    return Measurement(first - start, reported_tokens or pieces, last - first)


def show_estimate(args):
    print(f"{'Version':<8} {'Size':>8}  {'Fits?':<5} {'Fastest possible':>18}")
    for name, bits in BITS.items():
        size = model_size_gb(args.params, bits)
        speed = max_tokens_per_second(size, args.memory_speed)
        answer = "yes" if fits(size, args.ram) else "no"
        print(f"{name:<8} {size:>5.1f} GB  {answer:<5} {speed:>10.0f} tokens/s")


def show_measurement(args):
    client = OpenAI(base_url=args.server, api_key="not-needed")
    try:
        names = [model.id for model in client.models.list()]
    except APIConnectionError:
        sys.exit(f"Can't connect to {args.server}. Did you start the server?")
    if args.model not in names:
        sys.exit("Use one of these model names:\n  " + "\n  ".join(names))

    measure(client, args.model, "Say hello.")  # Load the model, so loading isn't timed.
    result = measure(client, args.model)
    print(f"Time to first token: {result.first_token_seconds:.2f} seconds")
    print(f"Speed: {result.tokens_per_second:.1f} tokens per second ({result.tokens} tokens)")
    if args.size and args.memory_speed:
        limit = max_tokens_per_second(args.size, args.memory_speed)
        share = 100 * result.tokens_per_second / limit
        print(f"Estimated limit: {limit:.0f} tokens per second. You got {share:.0f}% of it.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)

    estimate = commands.add_parser("estimate", help="predict size and speed from a model's name")
    estimate.add_argument("--params", type=float, required=True, help="billions of parameters")
    estimate.add_argument("--ram", type=float, required=True, help="your computer's RAM in GB")
    estimate.add_argument("--memory-speed", type=float, default=50, help="GB per second")
    estimate.set_defaults(run=show_estimate)

    timing = commands.add_parser("measure", help="time a model on the local server")
    timing.add_argument("model")
    timing.add_argument("--server", default=SERVER)
    timing.add_argument("--size", type=float, help="size of the model's file in GB")
    timing.add_argument("--memory-speed", type=float, help="GB per second")
    timing.set_defaults(run=show_measurement)

    args = parser.parse_args(argv)
    args.run(args)


if __name__ == "__main__":
    main()
