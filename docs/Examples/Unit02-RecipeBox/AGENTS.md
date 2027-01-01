# AGENTS.md

Recipe Box is a small command-line app that scales recipes and makes a shopping list.

## Layout

- `recipe_box/models.py`: the `Ingredient` and `Recipe` data classes
- `recipe_box/shopping.py`: scaling and combining. All the logic goes here
- `recipe_box/storage.py`: reads the JSON file
- `recipe_box/cli.py`: reads arguments and prints. No logic
- `tests/`: one file for new behavior, and `test_characterization.py` for old behavior

## Commands

- Run the app: `uv run python -m recipe_box.cli Pancakes Biscuits`
- Run the tests: `uv run pytest`
- Run the linter: `uv run ruff check .`

## Rules

- `Ingredient` and `Recipe` are frozen. Make a new one instead of changing one.
- Functions in `shopping.py` don't print or read files.
- Use only the standard library. Ask before you add a dependency.
- Never edit `tests/test_characterization.py`. If one of its tests fails, stop and say so.
- Work on one issue at a time, on its own branch.
- Run the tests and the linter before you say that you're done.
