# Answer Cascade: Unit 6 Example

Answers word problems with the smallest model that seems sure, and moves up to a larger one when it isn't. See [REQUIREMENTS.md](REQUIREMENTS.md) for what it does and how it compares with Lab 5.

```mermaid
graph LR
    Q["Question"] --> S["Small local model,<br>asked 3 times"]
    S -->|"answers agree"| A["Answer"]
    S -->|"they don't"| M["Medium local model,<br>asked 3 times"]
    M -->|"answers agree"| A
    M -->|"they don't"| P{"Private?"}
    P -->|"no"| C["Cloud model,<br>asked once"]
    P -->|"yes"| U["Best local answer,<br>marked not sure"]
    C --> A
```

## Run It

1. Start LM Studio's server, and turn on its setting for loading models when they're needed.
2. In `settings.toml`, put the names of a small and a medium model. Keep `openai/` in front of each name. It tells LiteLLM that the server uses OpenAI's format.
3. Run it with only the local models:

   ```
   uv sync
   uv run app.py --local-only ask "A pack of pens costs $4. How much do 3 packs cost?"
   uv run app.py --local-only compare
   ```

   On a Mac or Linux, use single quotes around a question with a dollar sign.

4. To add the cloud step, copy `.env.example` to `.env` and put in your API key. Then choose a cloud model in `settings.toml`, and look up its prices. Leave out `--local-only`.
5. Mark a question as private:

   ```
   uv run app.py ask --private "Sam owes 3 fees of 12 dollars. What's the total?"
   ```

Each question is added to `log.jsonl`.

## Run the Tests and the Linter

```
uv run pytest
uv run ruff check .
```

## Layout

| File | What it does |
| --- | --- |
| `settings.toml` | The models, in order, with prices |
| `cascade.py` | Asks the models, and decides when to move up |
| `app.py` | The commands, the log, and the comparison |
| `problems.json` | 10 problems with their answers |

## Sample Results

With Qwen3 0.6B as the small model and Qwen3 4B as the medium one, on a computer with no GPU, and no cloud model:

| Method | Right | Seconds | Answered by |
| --- | ---: | ---: | --- |
| Cascade | 10 of 10 | 257 | Small 6, medium 4 |
| Small only | 8 of 10 | 22 | |
| Medium only | 10 of 10 | 98 | |

## Things to Notice

- The cascade was as accurate as the medium model, but it took more than twice as long, because it asks each local model three times. With two local models, the medium one by itself is the better choice. A cascade makes more sense when the last step costs money, because most questions never get there.
- Try `agree = 2` in `settings.toml`. Does it get faster, and are the answers still right?
- A model can be wrong three times in the same way. Agreement means that it's consistent, not that it's right.
- The privacy check is at the top of the loop, before any call. It doesn't matter why the program got to that step.

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
