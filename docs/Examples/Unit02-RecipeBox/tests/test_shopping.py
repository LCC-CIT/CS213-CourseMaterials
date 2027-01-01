from recipe_box.models import Ingredient, Recipe
from recipe_box.shopping import scale, shopping_list


def recipe(*ingredients, servings=2):
    return Recipe("Test", servings, tuple(Ingredient(*i) for i in ingredients))


def test_scale_changes_every_amount():
    bigger = scale(recipe((1, "cup", "flour"), (2, "", "egg")), servings=6)
    assert [i.amount for i in bigger.ingredients] == [3, 6]
    assert bigger.servings == 6


def test_same_unit_is_added_together():
    items = shopping_list([recipe((1, "cup", "flour")), recipe((2, "cup", "flour"))])
    assert items == [Ingredient(3, "cup", "flour")]


def test_mixed_volumes_use_the_largest_unit():
    items = shopping_list([recipe((1, "tbsp", "sugar")), recipe((1, "tsp", "sugar"))])
    assert items == [Ingredient(1.33, "tbsp", "sugar")]


def test_all_three_volume_units_are_combined():
    items = shopping_list([recipe((1, "cup", "milk"), (4, "tbsp", "milk"), (12, "tsp", "milk"))])
    assert items == [Ingredient(1.5, "cup", "milk")]


def test_mixed_volumes_do_not_absorb_weights():
    items = shopping_list([recipe((3, "tsp", "salt"), (1, "tbsp", "salt"), (5, "g", "salt"))])
    assert items == [Ingredient(5, "g", "salt"), Ingredient(2, "tbsp", "salt")]
