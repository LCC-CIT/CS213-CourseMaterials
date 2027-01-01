# Event Extractor: Unit 3 Example

Reads an event announcement and turns it into data for a calendar, using a local model. See [REQUIREMENTS.md](REQUIREMENTS.md) for what it does and how it compares with Lab 3.

## Run It

1. Start LM Studio's server.
2. In `settings.toml`, set `model` to a model you have.
3. Run:

   ```
   uv sync
   uv run app.py add "Chess Club meets this Friday at 3:30 in the lounge. Free!"
   ```

Test one or more models on the 12 announcements in `data/announcements.csv`:

```
uv run app.py compare google/gemma-3-1b google/gemma-4-e2b
```

Add `--at-once 4` to send four requests at once, and see how the time changes.

## Run the Tests and the Linter

```
uv run pytest
uv run ruff check .
```

## Layout

| File | What it does |
| --- | --- |
| `settings.toml` | Server address, model name, and timeout |
| `extractor.py` | The event's schema, and the calls to the model |
| `app.py` | The commands, and the comparison table |
| `data/announcements.csv` | 12 announcements with the expected date, time, and cost |

## Things to Notice

- The schema guarantees the *shape* of the answer, not that it's true. Compare the *Valid* and *Fields right* columns.
- "Meets this Friday" means nothing unless the model knows what day the announcement was posted, so the app puts that in the prompt.

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
