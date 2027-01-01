"""Pin down what the app did before the change for issue 1. Don't edit these to make them pass."""

from recipe_box import cli
from recipe_box.models import Ingredient, Recipe
from recipe_box.shopping import shopping_list


def recipe(*ingredients):
    return Recipe("Test", 2, tuple(Ingredient(*i) for i in ingredients))


def test_counted_items_are_added_together():
    assert shopping_list([recipe((1, "", "egg")), recipe((3, "", "egg"))]) == [
        Ingredient(4, "", "egg")
    ]


def test_weight_and_volume_stay_on_separate_lines():
    items = shopping_list([recipe((1, "cup", "flour"), (100, "g", "flour"))])
    assert items == [Ingredient(1, "cup", "flour"), Ingredient(100, "g", "flour")]


def test_names_must_match_exactly():
    items = shopping_list([recipe((1, "cup", "Flour"), (1, "cup", "flour"))])
    assert len(items) == 2


def test_list_is_sorted_by_name():
    items = shopping_list([recipe((1, "", "egg"), (1, "cup", "butter"))])
    assert [i.name for i in items] == ["butter", "egg"]


def test_printed_list_for_one_recipe(capsys):
    cli.main(["Pancakes"])
    assert capsys.readouterr().out.splitlines() == [
        "3 tbsp butter",
        "1 egg",
        "1.5 cup flour",
        "1.25 cup milk",
        "1 tbsp sugar",
    ]
