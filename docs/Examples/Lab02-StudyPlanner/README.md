# Study Planner: Starter App for Lab 2

A small command-line app that keeps track of assignments. It's the existing codebase you'll work on with a coding agent in Lab 2. It has tests, and it also has some bugs and missing features. The issues for you to work on are in [ISSUES.md](ISSUES.md).

## Run It

```
uv sync
uv run planner add "Lab 2" "CS 213" 2027-01-21 --points 40
uv run planner week
uv run planner list
```

The data is saved in `.study_planner.json` in your home folder. Use `--file` to choose another file, for example `uv run planner --file test.json list`.

## Run the Tests and the Linter

```
uv run pytest
uv run ruff check .
```

## Layout

| File | What it does |
| --- | --- |
| `study_planner/models.py` | The `Assignment` data class |
| `study_planner/storage.py` | Reading and writing the JSON file, and reading dates |
| `study_planner/planner.py` | Which assignments are due, late, or worth the most points |
| `study_planner/cli.py` | The commands you type |
| `tests/` | Tests for the models and the planner |

There's no `AGENTS.md` yet. Writing one is part of the lab.

---

Starter code for CS 213 Lab 2, by Brian Bird, 2026. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
