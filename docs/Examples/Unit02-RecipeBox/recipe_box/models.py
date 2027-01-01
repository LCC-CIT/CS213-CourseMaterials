"""Data classes for recipes."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Ingredient:
    amount: float
    unit: str  # "cup", "tbsp", "tsp", "g", or "" for things you count, like eggs
    name: str


@dataclass(frozen=True)
class Recipe:
    title: str
    servings: int
    ingredients: tuple[Ingredient, ...]
