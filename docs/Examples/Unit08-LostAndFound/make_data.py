"""Make the training and validation data.

All the sentences are built from word lists in this file, so nobody else owns the data and
it has no private information. The test set, data/test.jsonl, was written separately, with
sentence patterns that aren't here.
"""

import json
import random
from pathlib import Path

DATA = Path(__file__).parent / "data"

ITEMS = {  # how people say it -> how the tag says it
    "backpack": "BACKPACK", "book bag": "BACKPACK", "rucksack": "BACKPACK",
    "water bottle": "BOTTLE", "thermos": "BOTTLE", "flask": "BOTTLE",
    "phone": "PHONE", "cell phone": "PHONE", "iPhone": "PHONE",
    "hoodie": "JACKET", "jacket": "JACKET", "coat": "JACKET",
    "set of keys": "KEYS", "key ring": "KEYS", "car key": "KEYS",
    "umbrella": "UMBRELLA", "notebook": "NOTEBOOK", "binder": "NOTEBOOK",
    "pair of glasses": "GLASSES", "pair of sunglasses": "GLASSES",
    "scarf": "SCARF", "calculator": "CALCULATOR",
}  # fmt: skip
COLORS = {
    "black": "BLACK", "blue": "BLUE", "navy": "BLUE", "sky blue": "BLUE", "red": "RED",
    "maroon": "RED", "green": "GREEN", "olive": "GREEN", "gray": "GRAY", "silver": "GRAY",
    "white": "WHITE", "cream-colored": "WHITE", "yellow": "YELLOW", "purple": "PURPLE",
}  # fmt: skip
PLACES = {
    "library": "LIBRARY", "gym": "GYM", "cafeteria": "CAFETERIA", "food court": "CAFETERIA",
    "parking lot": "PARKING", "parking garage": "PARKING", "bus stop": "BUS STOP",
    "computer lab": "LAB", "science lab": "LAB", "bookstore": "BOOKSTORE",
}  # fmt: skip
DAYS = {
    "Monday": "MON", "Tuesday": "TUE", "Wednesday": "WED", "Thursday": "THU", "Friday": "FRI",
}  # fmt: skip
PATTERNS = [
    "Someone turned in a {color} {item} from the {place} on {day}.",
    "Found a {color} {item} in the {place}, {day} afternoon.",
    "{day}: {color} {item}, left at the {place}.",
    "I found this {item} at the {place} on {day}. It's {color}.",
    "A student brought us a {item} ({color}) that was in the {place} {day} morning.",
    "hi, there was a {color} {item} sitting in the {place} when I got there {day}",
    "We have a {item} here. {color}, picked up {day} near the {place}.",
    "On {day} the janitor found a {color} {item} by the {place}.",
]


def make_example(message: str, tag: str) -> dict:
    """One example in chat format: the prompt's messages, and the answer we want."""
    return {
        "prompt": [{"role": "user", "content": f"Write the lost-and-found tag: {message}"}],
        "completion": [{"role": "assistant", "content": tag}],
    }


def random_example(rng: random.Random) -> dict:
    item, color = rng.choice(list(ITEMS)), rng.choice(list(COLORS))
    place, day = rng.choice(list(PLACES)), rng.choice(list(DAYS))
    message = rng.choice(PATTERNS).format(item=item, color=color, place=place, day=day)
    tag = f"{ITEMS[item]} | {COLORS[color]} | {PLACES[place]} | {DAYS[day]}"
    return make_example(message, tag)


def save(name: str, examples: list[dict]):
    DATA.mkdir(exist_ok=True)
    with open(DATA / name, "w", encoding="utf-8", newline="\n") as file:
        for example in examples:
            file.write(json.dumps(example) + "\n")


def main():
    rng = random.Random(0)
    unique = {}  # The key is the message, so an example can't be in both sets.
    while len(unique) < 440:
        example = random_example(rng)
        unique[example["prompt"][0]["content"]] = example
    examples = list(unique.values())
    save("train.jsonl", examples[:400])
    save("valid.jsonl", examples[400:])
    print("Saved 400 training examples and 40 validation examples.")


if __name__ == "__main__":
    main()
