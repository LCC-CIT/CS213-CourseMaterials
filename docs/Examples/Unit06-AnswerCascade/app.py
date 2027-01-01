"""Solve one problem with the cascade, or compare it with each model by itself."""

import argparse
import json
import sys
import tomllib
from pathlib import Path

from dotenv import load_dotenv

from cascade import Step, solve

HERE = Path(__file__).parent
LOG_FILE = Path("log.jsonl")


def log(result):
    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(result.to_log()) + "\n")


def ask_one(args, steps, settings):
    result = solve(args.question, steps, settings["samples"], settings["agree"], args.private)
    log(result)
    for line in result.path:
        print(" ", line)
    if result.answer is None:
        sys.exit("No model could answer.")
    note = "" if result.sure else " (not sure; check this one)"
    print(f"Answer: {result.answer:g}, from the {result.answered_by} model{note}")
    print(f"{result.seconds:.1f} seconds, ${result.cost:.6f}")


def compare(args, steps, settings):
    """Run the test problems with the cascade, and with each model by itself."""
    problems = json.loads((HERE / "problems.json").read_text(encoding="utf-8"))[: args.limit]
    print(f"{'Method':<10} {'Right':>7} {'Seconds':>8} {'Cost':>10}  Answered by")
    methods = {"cascade": steps} | {step.name: [step] for step in steps}
    for method, chosen in methods.items():
        samples, agree = settings["samples"], settings["agree"]
        if method != "cascade":
            samples = agree = 1  # A model by itself gets one try, as in a normal app.
        results = []
        for problem in problems:
            results.append(solve(problem["question"], chosen, samples, agree))
            log(results[-1])
        right = sum(r.answer == p["answer"] for r, p in zip(results, problems, strict=True))
        used = [r.answered_by or "nobody" for r in results]
        counts = ", ".join(f"{name} {used.count(name)}" for name in dict.fromkeys(used))
        seconds = sum(r.seconds for r in results)
        cost = sum(r.cost for r in results)
        print(f"{method:<10} {right:>3}/{len(problems):<3} {seconds:>8.1f} {cost:>10.6f}  {counts}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--settings", type=Path, default=HERE / "settings.toml")
    parser.add_argument("--local-only", action="store_true", help="leave out the cloud model")
    commands = parser.add_subparsers(required=True)

    one = commands.add_parser("ask", help="solve one problem")
    one.add_argument("question")
    one.add_argument("--private", action="store_true", help="never send it to the cloud")
    one.set_defaults(run=ask_one)

    many = commands.add_parser("compare", help="compare the cascade with each model")
    many.add_argument("--limit", type=int, help="use only this many problems")
    many.set_defaults(run=compare)

    args = parser.parse_args(argv)
    load_dotenv(HERE / ".env")
    settings = tomllib.loads(args.settings.read_text(encoding="utf-8"))
    steps = [Step(**step) for step in settings["steps"]]
    if args.local_only:
        steps = [step for step in steps if step.local]
    args.run(args, steps, settings)


if __name__ == "__main__":
    main()
