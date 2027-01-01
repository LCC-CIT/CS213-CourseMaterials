"""Scales recipes and combines their ingredients into a shopping list."""

from .models import Ingredient, Recipe

# How many teaspoons are in each unit of volume
TEASPOONS = {"tsp": 1, "tbsp": 3, "cup": 48}


def scale(recipe: Recipe, servings: int) -> Recipe:
    """The same recipe for a different number of people."""
    factor = servings / recipe.servings
    ingredients = tuple(Ingredient(i.amount * factor, i.unit, i.name) for i in recipe.ingredients)
    return Recipe(recipe.title, servings, ingredients)


def shopping_list(recipes: list[Recipe]) -> list[Ingredient]:
    """Every ingredient in the recipes, added together, sorted by name.

    Volumes of the same ingredient are combined, even if their units are different.
    """
    groups: dict[tuple[str, str], list[Ingredient]] = {}
    for recipe in recipes:
        for i in recipe.ingredients:
            kind = "volume" if i.unit in TEASPOONS else i.unit
            groups.setdefault((i.name, kind), []).append(i)
    return sorted((add_up(group) for group in groups.values()), key=lambda i: (i.name, i.unit))


def add_up(items: list[Ingredient]) -> Ingredient:
    """Combine amounts of one ingredient. Mixed volumes use the largest unit in the list."""
    units = {i.unit for i in items}
    if len(units) == 1:
        return Ingredient(sum(i.amount for i in items), items[0].unit, items[0].name)
    largest = max(units, key=TEASPOONS.__getitem__)
    teaspoons = sum(i.amount * TEASPOONS[i.unit] for i in items)
    return Ingredient(round(teaspoons / TEASPOONS[largest], 2), largest, items[0].name)
