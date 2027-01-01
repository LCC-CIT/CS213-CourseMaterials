# Garden Handbook: Unit 7 Example

Answers questions about a garden club's handbook, and compares three ways to search it. See [REQUIREMENTS.md](REQUIREMENTS.md) for what it does and how it compares with Lab 6.

## Run It

1. In LM Studio, download an embedding model and a chat model, and start the server.
2. Put both names in `settings.toml`. If you use a different embedding model, change the two prefixes to match it.
3. Run:

   ```
   uv sync
   uv run app.py ask "May I bring my puppy?"
   uv run app.py test
   ```

The first run makes the index. If you change the embedding model, `max_words`, or a document, make it again:

```
uv run app.py index
```

If you change to a different embedding model, delete the `index` folder first.

## Run the Tests and the Linter

```
uv run pytest
uv run ruff check .
```

## Layout

| File | What it does |
| --- | --- |
| `docs/` | The handbook |
| `chunks.py` | Splits the files into chunks |
| `search.py` | Search by meaning, by keyword, and both |
| `app.py` | The commands, and the prompt for the chat model |
| `questions.json` | 15 questions with the section that answers each one. Two have no answer in the handbook |

## Sample Results

With EmbeddingGemma 300M, 13 questions, and 3 results for each:

| Search | Right section first | Right section in the results |
| --- | ---: | ---: |
| By meaning | 11 | 13 |
| By keyword | 6 | 9 |
| Both | 10 | 12 |

## Things to Notice

- Hybrid search is often recommended, but here it's a little worse than searching by meaning. Keyword search can't match *puppy* with *dogs*, and it pulls the combined results down. Measure before you add something to your app.
- Keyword search does best with exact words that an embedding model may not know, such as *G-2*.
- Retrieval can be right when the answer is wrong. Ask *Can I sprinkle my tomatoes at lunchtime?* and check the answer against the section it cites. A small model may misread the exception for seedlings.
- Ask *Can I keep chickens in my plot?* The search always returns something, so the prompt has to let the model say that the handbook doesn't say.

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
