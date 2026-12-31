"""Sorts every message in a CSV file and prints the results."""

import argparse
import csv
import time

from . import llm
from .triage import triage


def main(argv=None):
    parser = argparse.ArgumentParser(prog="triage", description="Sort help desk messages.")
    parser.add_argument("file", nargs="?", default="data/messages.csv")
    args = parser.parse_args(argv)

    client = llm.make_client()
    correct = failed = total = 0
    start = time.time()
    with open(args.file, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            total += 1
            try:
                result = triage(client, row["message"])
            except ValueError as error:
                failed += 1
                print(f"{row['id']:>3}  could not sort: {error}")
                continue
            ok = result["category"] == row["expected_category"]
            correct += ok
            mark = "ok " if ok else "   "
            print(f"{row['id']:>3} {mark} {result['category']:<8} {result['priority']:<6} "
                  f"{result['summary']}")
    seconds = time.time() - start
    print(f"\n{correct} of {total} categories matched, {failed} answers couldn't be used, "
          f"{seconds:.1f} seconds")


if __name__ == "__main__":
    main()
