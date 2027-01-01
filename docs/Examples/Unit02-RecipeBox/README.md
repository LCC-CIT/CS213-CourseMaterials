# Recipe Box: Unit 2 Example

A worked example of using a coding agent to change code that already exists. See [REQUIREMENTS.md](REQUIREMENTS.md) for the goals and how it compares with Lab 2.

## Follow the Steps

1. [The issue](worklog/1-ISSUE.md)
2. [The plan](worklog/2-PLAN.md), with the prompt that asks for it
3. The change, in `worklog/3-change.diff`
4. [The review](worklog/4-REVIEW.md), and a decision about each finding

To try it yourself, copy this folder out of the course repository. Then undo the change, and start from the issue:

```
git init
git apply -R worklog/3-change.diff
git add .
git commit -m "Start from the code before the change"
```

## Run It

```
uv sync
uv run python -m recipe_box.cli Pancakes Biscuits
uv run python -m recipe_box.cli Omelet --servings 3
```

## Run the Tests and the Linter

```
uv run pytest
uv run ruff check .
```

## The Agent's Setup

Some of these names start with a dot, so your file browser may hide them.

| File | What it does |
| --- | --- |
| `AGENTS.md` | The layout, commands, and rules |
| `.claude/settings.json` | Permissions, and a hook that runs the tests after each edit |
| `.claude/commands/check-issue.md` | A custom command, `/check-issue` |
| `.github/workflows/checks.yml` | Runs the linter and tests on GitHub |

The `.claude` files are for Claude Code. Other agents have similar settings with different names and formats. The workflow runs only if `.github` is at the top of a repository, so it doesn't run from this folder.

## Things to Notice

- The characterization tests record what the app *did*, including that `Flour` and `flour` are different. That might not be what you want, but it isn't part of this issue.
- The agent isn't allowed to edit the characterization tests, so it can't make them pass by changing them.
- Most of the review findings didn't lead to a change. Deciding that is your job.

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
