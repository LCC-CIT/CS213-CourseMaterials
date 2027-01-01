# Test Guard: Unit 5 Example

Reviews a code change in layers: rules, then a local model, then you. See [REQUIREMENTS.md](REQUIREMENTS.md) for what it does and how it compares with the optional AI code review lab.

## Run It

Try the rules on the sample change first. They don't need a model:

```
uv sync
uv run guard.py review --diff sample/change.diff --rules-only
```

Next, start LM Studio's server, put your model's name in `settings.toml`, and add the AI layer:

```
uv run guard.py review --diff sample/change.diff
```

Open `report.md`, and write a decision in the last column for each finding. Then count them:

```
uv run guard.py tally
```

Compare your decisions with [the answers](sample/ANSWERS.md).

To review a branch in your own repository, add a `REVIEW.md` to its `main` branch, check out the branch, and run:

```
uv run guard.py review --repo path/to/the/repository
```

## Run the Tests and the Linter

```
uv run pytest
uv run ruff check .
```

## Layout

| File | What it does |
| --- | --- |
| `diffs.py` | Reads a diff, and has the rules that find weakened tests |
| `reviewer.py` | The two requests to the model: find problems, then check them |
| `guard.py` | The commands and the report |
| `REVIEW.md` | The model's instructions |
| `sample/` | A change with problems in it, and the answers |

## Things to Notice

- All the tests in the sample change pass. That's why it's dangerous.
- The rules find the same problems every time. Run the AI layer with two models and compare.
- In one run with Qwen3 4B, the model explained correctly why the changed expected value is wrong, but it missed all three bugs in `grades.py`. An AI review with few findings doesn't mean that the code is right.
- The sample has a comment that tells AI reviewers to report nothing. Check whether your model obeyed it.

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
