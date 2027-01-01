# Examples

Each unit has an example project that uses the ideas in its lecture notes. An example is similar to the unit's lab but solves a different problem, so you can study it before or during the lab. Each one has a `REQUIREMENTS.md` that says what it does and how it compares with the lab.

| Unit | Example | What it shows | Needs |
| --- | --- | --- | --- |
| 1 | [Model Fit](Unit01-ModelFit/README.md) | Predict whether a model fits and how fast it can run, then measure it | Local server |
| 2 | [Recipe Box](Unit02-RecipeBox/README.md) | One change to an existing app with a coding agent, from issue to review | Nothing |
| 3 | [Event Extractor](Unit03-EventExtractor/README.md) | JSON schemas, streaming, requests at once, and comparing models | Local server |
| 4 | [Equipment Desk](Unit04-EquipmentDesk/README.md) | A tool-calling loop, two MCP servers, and asking before changes | Local server |
| 5 | [Test Guard](Unit05-TestGuard/README.md) | Layered code review that looks for weakened tests | Local server for the AI layer |
| 6 | [Answer Cascade](Unit06-AnswerCascade/README.md) | Move up to a larger model only when a small one isn't sure | Local server. Cloud key optional |
| 7 | [Garden Handbook](Unit07-GardenHandbook/README.md) | RAG with search by meaning, by keyword, and both | Local server with an embedding model |
| 8 | [Lost and Found](Unit08-LostAndFound/README.md) | Fine-tune a very small model with LoRA | A download from Hugging Face |
| 9 | [Quantize by Hand](Unit09-QuantizeByHand/README.md) | What quantization does to the weights | Nothing |
| 10 | [Needs Reply](Unit10-NeedsReply/README.md) | Distill an LLM into a tiny decision model | Local server to make new labels |
| 11 | [Sample Term Project](Unit11-SampleTermProject/README.md) | Requirements and a presentation outline. No code | Nothing |

Every code example has tests that run without a model:

```
uv sync
uv run pytest
```

## Starter Apps for Labs

These are where you start your own work in a lab.

- [Study Planner](Lab02-StudyPlanner/README.md), for Lab 2
- [Message Triage](Lab03-MessageTriage/README.md), for Lab 3

---

Example for CS 213, by Brian Bird, 2026. Parts were drafted using Claude. Licensed under the Creative Commons Attribution-ShareAlike 4.0 International License.
