# Lost and Found: Unit 8 Example

Fine-tunes a very small model to turn messages about lost items into tags, such as `UMBRELLA | RED | LIBRARY | TUE`. See [REQUIREMENTS.md](REQUIREMENTS.md) for what it does and how it compares with Lab 7.

## Run It

The model is SmolLM2 135M Instruct, which has an Apache 2.0 license. The download is about 270 MB, and PyTorch is much bigger, so do this on a fast connection. You don't need a GPU.

```
uv sync
uv run train.py
uv run evaluate.py
```

On a 4-core computer with no GPU, training took about 4 minutes. To check your setup first, run `uv run train.py --max-steps 5`.

Add `--show` to `evaluate.py` to see every answer.

The data is already in the `data` folder. To make the training data again, or to change it, edit and run `make_data.py`.

## Use It in LM Studio

Convert the merged model to GGUF with llama.cpp, as in Lab 7:

```
python path/to/llama.cpp/convert_hf_to_gguf.py merged --outfile lost-and-found.gguf
```

Put the file in LM Studio's models folder, in two folders of its own, such as `my-models/lost-and-found/`. Then send it a message that starts the same way as the training data:

```
Write the lost-and-found tag: Somebody left a gray scarf in the gym on Friday.
```

## Run the Tests and the Linter

These check the data. They don't train a model.

```
uv run pytest
uv run ruff check .
```

## Layout

| File | What it does |
| --- | --- |
| `make_data.py` | Makes the training and validation data |
| `data/` | The training, validation, and test sets |
| `train.py` | Trains the LoRA adapter, and merges it into the model |
| `evaluate.py` | Compares the original and fine-tuned models |
| `tags.py` | Checks and scores a tag |

## Sample Results

| Model | Valid tags | Parts right | Completely right |
| --- | ---: | ---: | ---: |
| Original | 0 of 20 | 0 of 80 | 0 of 20 |
| Original, with instructions in the prompt | 2 of 20 | 0 of 80 | 0 of 20 |
| Fine-tuned | 19 of 20 | 76 of 80 | 19 of 20 |

LoRA trained only 1.4% of the weights. The validation loss was 0.019 after the first epoch and 0.007 after the second.

## Things to Notice

- Look at the two valid tags from the original model, using `--show`. It copied the example from the instructions, so the format was right and every part was wrong.
- The fine-tuned model didn't learn general English from 400 examples. It already knew English, and it learned the format and the word lists.
- The test messages use different sentence patterns from the training data. If you test with the same patterns, you can't tell learning from memorizing.
- Ask the fine-tuned model something else, such as *What is the capital of Oregon?* Check whether it got worse at other things.
- A larger model might do this job with only a prompt. Try that before you fine-tune.

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
