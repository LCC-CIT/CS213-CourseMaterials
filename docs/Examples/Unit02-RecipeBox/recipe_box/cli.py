"""Command-line interface for the recipe box."""

import argparse
import sys
from pathlib import Path

from . import shopping, storage
from .models import Ingredient


def format_ingredient(i: Ingredient) -> str:
    return " ".join(part for part in (f"{i.amount:g}", i.unit, i.name) if part)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="recipes", description="Make a shopping list.")
    parser.add_argument("titles", nargs="+", help="recipe titles")
    parser.add_argument("--servings", type=int, help="how many people to cook for")
    parser.add_argument("--file", type=Path, default=Path("data/recipes.json"))
    args = parser.parse_args(argv)

    box = storage.load(args.file)
    chosen = []
    for title in args.titles:
        if title not in box:
            sys.exit(f"No recipe named {title}. Try one of these: {', '.join(box)}")
        recipe = box[title]
        chosen.append(shopping.scale(recipe, args.servings) if args.servings else recipe)
    for item in shopping.shopping_list(chosen):
        print(format_ingredient(item))


if __name__ == "__main__":
    main()
