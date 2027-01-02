---
title: "Optional Lab: AI Code Review"
description: Optional lab for week 5. Write review instructions, get an AI review of a pull request, build a small reviewer that uses a local model, and compare AI and human reviews.
keywords: AI code review, pull request, review instructions, LM Studio, local model, structured output
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Optional Lab: AI Code Review</h1>

<h2>Lab Instructions</h2>

[TOC]

*Draft: these instructions are a first draft, to be revised.*

## Objectives

By the end of this lab you will be able to:

- Write review instructions that an AI reviewer can follow.
- Get an AI review of a pull request, and decide which findings are real.
- Build a small AI reviewer that sends a diff to a local model and gets its findings back in a fixed format.
- Compare what an AI reviewer finds with what a human reviewer finds.

## Before You Start

- Read the lecture notes, [AI Code Review](../../LectureNotes/CS213-Unit05-3-AiCodeReview.md).
- Optional: look at the example for this unit, [Test Guard](../../Examples/Unit05-TestGuard/README.md). It reviews a change in layers and looks for weakened tests.
- This lab is optional. <!-- TODO: decide whether it's extra credit, and how many points -->
- You need a pull request to review. Use one of these:
  - Your pull request from [Lab 2](../Lab02-AgenticCoding/CS213-Lab02-AgenticCoding.md).
  - Your Lab 4 code. Put it on a branch, and open a pull request into your `main` branch.
  - Your lab partner's Lab 4, if they agree. You're already reviewing it this week, so this lab lets you compare your own review with an AI's.
- Have LM Studio's server running with a model, as in [Lab 1](../Lab01-LocalLLM/CS213-Lab01-LocalModels.md). A model of 4B parameters or more will give better reviews.

## Part 1: Write Review Instructions

1. In the repository you'll review, make a file named `REVIEW.md`.
2. Write 10 to 15 specific rules, following [Writing Review Instructions](../../LectureNotes/CS213-Unit05-3-AiCodeReview.md#writing-review-instructions) in the lecture notes. Include:
   - What to flag, such as bugs, missing error handling, secrets in the code, and weakened tests.
   - What *not* to flag, such as formatting that the linter already checks.
   - How to write each comment: the severity, what could go wrong, and a suggested fix.
3. Commit it to your `main` branch, so that it isn't part of the pull request you review.

## Part 2: Get an AI Review of the Pull Request

Use one of these, depending on what you have:

- **A review bot:** if you have GitHub Copilot, add Copilot as a reviewer on the pull request.
- **A coding agent:** check out the pull request's branch and run your agent's review command, such as `/code-review` in Claude Code. Tell it to follow `REVIEW.md`.

Save the AI's findings. A screenshot of the pull request, or the agent's output in a text file, is fine.

If you can't use either one, skip to Part 3. Your own reviewer counts as your AI review.

## Part 3: Build Your Own Reviewer

Write a Python program, `review.py`, that reviews a branch with a local model.

1. Make a `uv` project, and add the OpenAI SDK and Pydantic:

   ```
   uv init --no-package ai_reviewer
   cd ai_reviewer
   uv add openai pydantic
   ```

2. Start from this outline, and fill in the parts marked `TODO`:

   ```python
   """Review a git branch with a local model, and print the findings."""

   import subprocess
   import sys
   from pathlib import Path

   from openai import OpenAI
   from pydantic import BaseModel

   SERVER = "http://127.0.0.1:1234/v1"
   MODEL = "your-model-name"


   class Finding(BaseModel):
       file: str
       line: int
       severity: str  # "high", "medium", or "low"
       message: str
       suggested_fix: str


   class Review(BaseModel):
       findings: list[Finding]


   def get_diff(repo: Path, base: str = "main") -> str:
       """The changes on the current branch since it left the base branch."""
       result = subprocess.run(
           ["git", "diff", f"{base}...HEAD"], cwd=repo, capture_output=True, text=True, check=True
       )
       return result.stdout


   def review(diff: str, instructions: str) -> Review:
       client = OpenAI(base_url=SERVER, api_key="not-needed")
       # TODO: send the instructions as the system message and the diff as the user message.
       # TODO: use the Review model's JSON schema as the response format, as in Lab 3.
       # TODO: validate the answer with Review.model_validate_json() and return it.
       raise NotImplementedError


   def main():
       repo = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
       diff = get_diff(repo)
       if not diff:
           sys.exit("No changes to review.")
       instructions = (repo / "REVIEW.md").read_text(encoding="utf-8")
       result = review(diff, instructions)
       # TODO: print the findings, sorted with high severity first.


   if __name__ == "__main__":
       main()
   ```

3. Run it on the pull request's branch:

   ```
   uv run review.py path/to/the/repository
   ```

4. Add a second pass: for each finding, send the model the finding and the code around that line, and ask whether the finding is real. Print only the findings it confirms, and count how many it removed.

5. Time each run, and record how long the diff was.

## Part 4: Triage and Compare

1. Make a table of every finding from Part 2 and Part 3. For each one, write its category from [Triage](../../LectureNotes/CS213-Unit05-3-AiCodeReview.md#triage-deciding-what-to-do-with-each-finding) in the lecture notes: real problem, real but low value, false positive, or outside this change.
2. Now review the pull request yourself, as a human reviewer. Use the code review form for the lab, and the questions in [The Human Reviewer's Job](../../LectureNotes/CS213-Unit05-3-AiCodeReview.md#the-human-reviewers-job).
3. Compare: which problems did only the AI find, which did only you find, and which did both?
4. Fix the real problems, and reply on the pull request to the false positives with the reason they're wrong.

## Write Your Report

Put your report in the reviewer project's `README.md` file. Use these headings:

1. **My Review Instructions:** your `REVIEW.md`, and one rule you'd change after seeing the results.
2. **Findings:** your table from Part 4, and the share of findings that were real for each reviewer.
3. **The Second Pass:** how many findings it removed, and whether it removed any real ones.
4. **AI vs. Human:** what each kind of reviewer was better at, with examples.
5. **When I'd Use an AI Reviewer:** one situation where it helps, and one where you wouldn't trust it, with reasons.

## Submitting Your Lab Work on Canvas

This lab is optional. Submit it by Sunday, Feb. 7. <!-- TODO: confirm the due date --> There's no code review for this lab.

Submit a link to your GitHub repository, not a zip file. If the repository is private, add your instructor as a collaborator. Don't put the `.venv` folder in the repository. Include:

- `review.py`, `pyproject.toml`, and `uv.lock`
- A copy of your `REVIEW.md`
- The AI findings from Part 2, if you did it
- A link to the pull request you reviewed
- `README.md` with your report

## Grading Criteria

<!-- TODO: decide how this optional lab is scored -->

| **Requirement** | **Points** |
| --- | ---: |
| `REVIEW.md` with specific rules | 6 |
| AI review of a pull request, from a tool or your own reviewer | 6 |
| `review.py` returns findings in the schema, from a local model | 10 |
| Second pass that checks each finding | 6 |
| Triage table and comparison with a human review | 6 |
| Report | 6 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| `git diff` prints nothing | Check that you're on the pull request's branch, and that the branch has commits that `main` doesn't. |
| The model's answer isn't valid JSON | Check that you sent the schema as the response format. Some small models need a larger context for a long diff. |
| The review is very slow | Review a smaller pull request, or send one file's diff at a time. |
| The model reports problems on lines that weren't changed | Tell it in the instructions to comment only on lines that start with `+` in the diff. |
| Every finding is about style | Add a rule to `REVIEW.md` that says not to comment on formatting. |

## Reference

- <a href="https://google.github.io/eng-practices/review/reviewer/looking-for.html" target="_blank">What to look for in a code review</a>&mdash;Google Engineering Practices
- <a href="https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review" target="_blank">Using GitHub Copilot code review</a>&mdash;GitHub Docs
- <a href="https://code.claude.com/docs/en/code-review" target="_blank">Code Review</a>&mdash;Claude Code documentation
- <a href="https://lmstudio.ai/docs/developer/openai-compat/structured-output" target="_blank">Structured output</a>&mdash;LM Studio
- <a href="https://lcc-cit.github.io/CS212-CourseMaterials/Labs/CodeReviewProcedure.html" target="_blank">Code review procedure</a>&mdash;CS 212 labs



*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
