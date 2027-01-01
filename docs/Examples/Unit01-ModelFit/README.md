# Model Fit: Unit 1 Example

Predicts whether a model will fit on your computer and how fast it can run, then measures a real one. See [REQUIREMENTS.md](REQUIREMENTS.md) for what it does and how it compares with Lab 1.

## Run It

Estimate the sizes and speeds for an 8B model on a laptop with 16 GB of RAM:

```
uv sync
uv run model_fit.py estimate --params 8 --ram 16 --memory-speed 50
```

Then start LM Studio's server and measure a model. Use the name that LM Studio shows, and the size of the model's file:

```
uv run model_fit.py measure google/gemma-3-1b --size 0.8 --memory-speed 50
```

To find your memory speed, search for your computer's model and "memory bandwidth". Many laptops are between 50 and 120 GB per second.

For Jan, add `--server http://127.0.0.1:1337/v1`.

## Run the Tests and the Linter

```
uv run pytest
uv run ruff check .
```

## Things to Notice

- `measure` streams the answer. Without streaming, you couldn't tell waiting time from writing time.
- The real speed is always lower than the estimate, because the estimate is a limit, not a prediction. A much lower speed can mean that part of the model didn't fit on the GPU.

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
