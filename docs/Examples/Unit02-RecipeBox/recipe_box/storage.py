"""Reads recipes from a JSON file."""

import json
from pathlib import Path

from .models import Ingredient, Recipe


def load(path: Path) -> dict[str, Recipe]:
    """All the recipes in the file, by title."""
    recipes = {}
    for item in json.loads(path.read_text(encoding="utf-8")):
        ingredients = tuple(Ingredient(*values) for values in item["ingredients"])
        recipes[item["title"]] = Recipe(item["title"], item["servings"], ingredients)
    return recipes
