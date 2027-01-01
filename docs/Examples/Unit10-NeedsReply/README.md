# Needs Reply: Unit 10 Example

Distills a local LLM into a tiny decision model that decides whether a forum post needs a reply from the instructor. See [REQUIREMENTS.md](REQUIREMENTS.md) for what it does and how it compares with Lab 9.

```mermaid
graph LR
    P["200 practice posts,<br>no labels"] --> T["Teacher:<br>a local LLM"]
    T -->|"asked two ways"| F["Keep the answers<br>that agree"]
    F --> S["Student:<br>learns from the labels"]
    N["A new post"] --> S
    S -->|"sure"| D["Reply or skip"]
    S -->|"not sure"| H["Ask the teacher<br>or a person"]
```

## Run It

The teacher's labels are already in `data/teacher_labels.jsonl`, so you can train the student without a server:

```
uv sync
uv run student.py
uv run compare.py --student-only
```

To use your own teacher, start LM Studio's server and put the model's name in `settings.toml`. Making the labels can take several minutes.

```
uv run teacher.py
uv run student.py
uv run compare.py
```

## Run the Tests and the Linter

```
uv run pytest
uv run ruff check .
```

## Layout

| File | What it does |
| --- | --- |
| `make_posts.py` | Makes the practice posts from sentence patterns |
| `teacher.py` | Asks the LLM about each post in two ways, and keeps the consistent answers |
| `student.py` | Trains the decision model |
| `compare.py` | Tests both models on 30 posts with known answers |
| `data/` | The practice posts, the teacher's labels, and the test posts |

The labels in `data/teacher_labels.jsonl` came from Qwen3 4B, which has an Apache 2.0 license.

## Sample Results

| Model | Right | Time for each post | Size |
| --- | ---: | ---: | ---: |
| Teacher, Qwen3 4B | 29 of 30 | 1,400 ms | 2.5 GB |
| Student | 22 of 30 | Less than 1 ms | 18 KB |

When the student had to be at least 75% sure, it decided about 14 of the 30 posts and got 11 right. It handed off the other 16.

## Things to Notice

- The student is thousands of times faster than the teacher, but it makes more mistakes. It learned from 28 sentence patterns, so it knows the words in them and not much else. How would you get better practice posts?
- It saw *link* and *404* in the training posts, but it has never seen *Zoom*. The teacher understands both, because it already knows English.
- A probability is only useful if it's honest. Of the 9 posts where the student said *reply*, 3 were wrong, so 75% sure doesn't mean much yet.
- In this project, which mistake is worse: a student who needs help and is skipped, or an extra post for the instructor to read? Change `decide()` to match your answer.
- The student can't explain itself. Would you let it decide which students get help, with nobody checking?

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
