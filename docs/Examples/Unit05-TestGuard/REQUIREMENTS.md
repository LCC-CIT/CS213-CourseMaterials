# Requirements: Test Guard

A command-line program that reviews a code change in layers and pays special attention to weakened tests. AI-written changes sometimes pass because the tests were changed, so this is a check worth automating.

## Concepts It Illustrates

From [AI Code Review](../../LectureNotes/CS213-Unit05-3-AiCodeReview.md):

- Layered review: automatic checks, then an AI, then a person
- Review instructions in `REVIEW.md`
- A second pass that removes false positives
- Triage, and keeping track of how many findings were real
- Prompt injection in the code under review

It also reviews weeks 1 to 4: a local model, a JSON schema, and validating answers.

## How It Compares with the Optional Lab

| | **[Optional lab](../../Labs/LabOptional-AiCodeReview/CS213-OptionalLab-AiCodeReview.md)** | **This example** |
| --- | --- | --- |
| Looks for | Any problem | Weakened tests first, then wrong answers |
| First layer | The AI | Rules written in Python, with no AI |
| Comparison | AI and human reviewers | Rules and AI |

## Functional Requirements

1. The program reviews the current branch of a git repository, or a file made with `git diff`.
2. Rules find tests that were turned off, tests that were deleted, assertions that were removed, assertions that can't fail, and expected values that were changed.
3. A local model then looks for other problems. Its instructions are in `REVIEW.md`, and its answer has to follow a JSON schema.
4. When it reviews a repository, the program reads `REVIEW.md` from the base branch, so a branch can't change the instructions for its own review.
5. An AI finding is dropped if it points to a line that wasn't added in the change.
6. The model checks each of its findings in a second request, and only the ones it confirms are kept.
7. The report is a Markdown table with an empty column for a person's decision about each finding.
8. The `tally` command counts how many findings from each layer were real.
9. Only the rules can make the program end with an error code. The AI comments, and a person approves.

## Acceptance Criteria

- In `sample/change.diff`, the rules find the four problems listed in `sample/ANSWERS.md`.
- Moving an assertion to another line isn't a finding.
- If the server isn't running, the rules still work.
- The tests run without a model.

## Out of Scope

- Posting comments on GitHub
- Languages other than Python
