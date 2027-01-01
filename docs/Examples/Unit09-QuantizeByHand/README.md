# Quantize by Hand: Unit 9 Example

Quantizes a small neural network with code you can read, and shows what it loses. See [REQUIREMENTS.md](REQUIREMENTS.md) for what it does and how it compares with Lab 8.

## Run It

You don't need an LLM or a server for this example.

```
uv sync
uv run experiment.py
```

## Run the Tests and the Linter

```
uv run pytest
uv run ruff check .
```

## Layout

| File | What it does |
| --- | --- |
| `quantize.py` | Turns weights into small whole numbers, and back |
| `network.py` | Trains the network, runs it, and measures accuracy and perplexity |
| `experiment.py` | The three experiments |

## Sample Results

Your numbers may be a little different.

| Version | Size | Error | Accuracy | Perplexity |
| --- | ---: | ---: | ---: | ---: |
| Original, 32 bits | 25.2 KB | 0.0% | 97.8% | 1.074 |
| 8 bits | 6.7 KB | 0.5% | 97.8% | 1.075 |
| 4 bits | 3.6 KB | 8.5% | 97.8% | 1.087 |
| 3 bits | 2.8 KB | 19.7% | 96.3% | 1.143 |
| 2 bits | 2.0 KB | 61.3% | 62.0% | 10.364 |

## Things to Notice

- Down to 4 bits, almost nothing is lost. Then the quality drops quickly. LLMs follow a similar pattern, which is why 4-bit versions are so popular.
- Perplexity changes before accuracy does. It can show that a model is getting less sure, even when its answers are still right.
- At 4 bits, the size isn't exactly 1/8 of the original, because the scales take up space too. Bigger blocks need fewer scales, but they have more error.
- In experiment 3, protecting the smallest layer helps the most. Formats like Q4_K_M use the same idea, and keep more bits for the weights that matter most.
- Perplexity at 2 bits is worse than guessing, which would be 10. The network isn't only wrong, it's sure of its wrong answers.

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
