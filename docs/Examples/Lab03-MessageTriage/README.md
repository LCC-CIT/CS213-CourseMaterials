# Message Triage: Starter App for Lab 3

A small app that sorts messages sent to a computer lab's help desk. For each message it asks an LLM for a category, a priority, and a short summary. It calls a cloud model through OpenRouter, the same way as the CS 212 chat completion examples, and it asks for JSON in the prompt.

Use this app in Lab 3 if you don't have your own app from CS 212 Lab 7. In the lab you'll move it to a local model, have the server enforce a JSON schema, stream answers, send requests at once, and compare models.

## Run It

1. Copy `.env.example` to `.env`, and put in your OpenRouter API key and a model name.
2. Run:

   ```
   uv sync
   uv run triage
   ```

It sorts the 20 messages in `data/messages.csv`, compares each category with the expected one, and prints how many matched and how long it took.

## Run the Tests and the Linter

The tests don't call a model, so they don't need an API key.

```
uv run pytest
uv run ruff check .
```

## Layout

| File | What it does |
| --- | --- |
| `triage/config.py` | Reads the settings from `.env` |
| `triage/llm.py` | Sends a prompt to the chat completion API |
| `triage/triage.py` | The prompt, and reading and checking the model's JSON answer |
| `triage/cli.py` | Sorts every message in a CSV file and prints the results |
| `data/messages.csv` | 20 test messages with the expected category and priority |
| `tests/` | Tests that use a fake model |

---

Starter code for CS 213 Lab 3, by Brian Bird, 2026. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
