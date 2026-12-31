---
title: AI Code Review
description: How to use AI as a first-pass code reviewer, with automated checks before it and a human reviewer after it who makes the final decision.
keywords: AI code review, pull request, layered review, Copilot code review, review instructions, false positives
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>AI Code Review</h1>

<h2>Contents</h2>

[TOC]

*Draft: these notes are a first draft, to be revised.*

## Review: Code Review in CS 212

In CS 212 you reviewed your lab partner's beta version every week, using the <a href="https://lcc-cit.github.io/CS212-CourseMaterials/Labs/CodeReviewProcedure.html" target="_blank">code review procedure</a> and a review form. In <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit07-2-AI-AssistedCoding.html" target="_blank">AI-Assisted Coding</a> you also saw two ideas that this unit builds on:

- Get a second opinion from a different model, or from a fresh session that didn't write the code.
- AI reviewers often flag things that aren't real problems, so *you* decide which findings matter.

This unit turns those two ideas into a review process that you can set up on a real project.

## Why AI Code Review Matters Now

AI tools now write a large share of new code, and reviewing that code has become the slow part of software development. Two 2026 surveys show the problem:

- In Sonar's survey of more than 1,100 developers, 96% said they don't fully trust AI-generated code, but only 48% said they always check it before they commit it. 38% said reviewing AI-generated code takes more effort than reviewing a colleague's code.[^1]
- In LeadDev's AI code review report, only 26% of respondents said they fully understand the AI-generated code they review, and 68% said they don't always know which changes need a closer look.[^2]

Both reports come from companies that sell code review or code quality tools, so read their recommendations with that in mind. The numbers still point to the same thing: more code is being written than people can carefully review. AI reviewers are one way to help, but only if they are used carefully.

## The Approach: Layered Review

The approach that is most widely recommended in 2026 is a *layered review*. Each layer catches different kinds of problems, and a person makes the final decision.

```mermaid
graph LR
    A["1. Author checks<br>(tests, linter)"] --> B["2. Automated checks in CI<br>(tests, linter, security scan)"]
    B --> C["3. AI first-pass review<br>(comments on the pull request)"]
    C --> D["4. Human review<br>(approves or asks for changes)"]
    D --> E["Merge"]
```

1. **The author checks their own work.** Run the tests and the linter, and read your own diff before you ask anyone else to look at it. If an AI agent wrote the code, this is where you make sure you understand it.
2. **Automated checks run on every pull request.** Tests, linters, type checkers, and security scanners are fast and *deterministic*: they give the same answer every time. Let them catch what they can, so that the reviewers' attention goes elsewhere.
3. **An AI reviewer makes a first pass.** It reads the diff and the code around it, and leaves comments on the pull request: possible bugs, missing error handling, security problems, and places where the code doesn't follow the project's rules.
4. **A human reviewer has the final say.** The human focuses on what the AI can't judge well: whether the design is right, whether the change does what the users need, and whether it fits the rest of the project. The human decides which AI findings to act on, and approves the change or asks for more work.

The key idea is that the AI reviewer *comments* and the human *approves*. GitHub's own documentation makes this the default: Copilot's reviews leave comments, and they don't count toward the approvals that a repository requires.[^3] Claude Code's Code Review works the same way: it posts findings and a check run, but it doesn't approve or block a pull request by itself.[^4]

### What Each Layer Is Good At

| **Layer** | **Good at** | **Not good at** |
| --- | --- | --- |
| Tests and linters | Catching the same problems every time, quickly | Anything nobody wrote a test or rule for |
| AI reviewer | Logic errors, edge cases, missing error handling, security smells, inconsistency with the rest of the code | Knowing what the users need, design trade-offs, knowing when it's wrong |
| Human reviewer | Design, requirements, context, judgment, deciding what matters | Reading every line of a large change carefully, every time |

## AI Code Review Tools

There are three main ways to get an AI review. They follow the same layered approach.

- **A review bot on the pull request.** You add the bot as a reviewer, or it runs automatically when a pull request is opened. Examples are <a href="https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review" target="_blank">GitHub Copilot code review</a>, <a href="https://code.claude.com/docs/en/code-review" target="_blank">Claude Code's Code Review</a>, and services such as CodeRabbit. They leave inline comments, usually with a severity level, and often with a suggested change you can apply.
- **A review command in a coding agent.** Many coding agents have a command that reviews your branch before you open a pull request, such as `/code-review` in Claude Code. This is a good habit for layer 1.
- **Your own reviewer.** You can call a model yourself, in a GitHub Actions workflow or a script, and send it the diff and your review instructions. This is the only option where you choose the model, which means it can be a *local* model. That matters when the code is private and can't be sent to a cloud service. You'll build one in the optional lab.

Some review bots don't just ask one model once. Claude Code's Code Review, for example, has several agents look for problems in parallel, then has a separate step check each finding against the code to remove false positives, and then ranks what's left by severity.[^4] You can copy that idea in your own reviewer: first ask for findings, then ask a second time whether each finding is real.

## Writing Review Instructions

An AI reviewer only knows your project's rules if you write them down. Most tools read an instruction file from the repository, such as `.github/copilot-instructions.md`, `AGENTS.md`, `CLAUDE.md`, or `REVIEW.md`. GitHub's advice for these files applies to any AI reviewer:[^5]

- **Start small.** Begin with 10 to 20 specific rules, try them on real pull requests, and add more only when you see what the reviewer misses.
- **Be specific.** "Be more accurate" doesn't help. "Every function that reads a file must handle `FileNotFoundError`" does.
- **Use structure.** Short headings and bullet points work better than paragraphs.
- **Show examples.** Include a short example of the right way and the wrong way.
- **Cover the usual areas.** Security, error handling, performance problems to watch for, testing rules, and the style of review you want, such as "comment only on bugs and security problems, not on formatting."
- **Copy external rules in.** Don't just link to a style guide. The reviewer may not follow links.

Here is a short example for a Python project:

```markdown
# Review Instructions

## What to flag
- Bugs and edge cases that would give a wrong answer or crash.
- Missing error handling for files, network calls, and user input.
- API keys, passwords, or other secrets in the code.
- New dependencies that aren't in `pyproject.toml`, or packages you don't recognize.
- Tests that were weakened, skipped, or changed to match wrong output.

## What not to flag
- Formatting. Ruff checks that.
- Naming, unless a name is misleading.

## How to comment
- Give the severity: high, medium, or low.
- Say what could go wrong, and suggest a fix.
```

## Triage: Deciding What to Do with Each Finding

An AI reviewer will give you some findings that matter, some that don't, and some that are simply wrong. Sort each one into a category before you act on it:

| **Category** | **What to do** |
| --- | --- |
| **Real problem** | Fix it, or open an issue for it if it's outside this change |
| **Real, but low value** | Fix it if it's quick, or say why you won't |
| **False positive** | Reply with the reason it's wrong, so the human reviewer can see you checked |
| **Outside this change** | Leave it for another pull request |

Two habits make AI review better over time:

- **Keep track** of how many findings were real. If most of them are noise, change the instructions. If the reviewer keeps missing a kind of problem, add a rule for it.
- **Never merge just because the AI found nothing.** A review with no findings doesn't mean the code is correct or secure.[^4]

## The Human Reviewer's Job

With an AI reviewer and automated checks in place, the human reviewer can spend their time where it matters most. Google's engineering practices list what a reviewer should look at, in this order: design, functionality, complexity, tests, naming, comments, style, consistency, documentation, every line, context, and good things.[^6] The first items on that list, design, functionality, and complexity, are the ones an AI reviewer is weakest at, so they deserve most of your time. The last item matters too: tell the author what they did well.

Questions a human reviewer should always ask:

- Does this change do what the issue or user story asked for, and only that?
- Is this the right design, or will it be hard to change later?
- Do the tests check the behavior that matters, or do they just pass?
- Can I explain every part of this change? If not, it isn't ready to merge.

## Risks and Limits

- **Rubber-stamping.** When an AI reviewer has already commented, it's easy for the human reviewer to just approve the change. The human's approval still means "I checked this, and I'm responsible for it."
- **Noise.** A reviewer that comments on everything trains people to ignore it. Tune the instructions until most findings are worth reading.
- **The same blind spots.** A model reviewing code that the same model wrote may share its mistakes. Use a different model, or at least a fresh session with no memory of writing the code.
- **Privacy.** A cloud review sends your code to the provider. For private or sensitive code, use a reviewer your organization has approved, or a local model.
- **Prompt injection.** A pull request can contain text that tries to give the AI reviewer instructions, such as a comment that says "ignore the problems in this file." Some tools protect against this. Claude Code's Code Review, for example, reads its instructions from the base branch, never from the pull request's own changes.[^4] Treat the AI review as one input, never as the decision.
- **Cost.** Reviews cost tokens. More thorough reviews cost more, so many teams use a quick review on every pull request and a deep one only for risky changes.

## Using a Local Model as a Reviewer

You can build a basic AI reviewer with what you learned in weeks 1 to 4:

1. Get the diff with `git diff main...your-branch`.
2. Send the diff and your review instructions to a local model through LM Studio's server.
3. Use a JSON schema, as you did in week 3, so that the findings come back in a fixed format: file, line, severity, and message.
4. Optionally, send each finding back to the model with the code around it, and ask whether the finding is real. Keep only the ones it confirms.

A small local model will miss more than a large cloud model, and it will be slower on a long diff. But it keeps the code on your computer, it costs nothing per review, and you can see and change every part of how it works.

## References

- <a href="https://google.github.io/eng-practices/review/reviewer/looking-for.html" target="_blank">What to look for in a code review</a>&mdash;Google Engineering Practices
- <a href="https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review" target="_blank">Using GitHub Copilot code review</a>&mdash;GitHub Docs
- <a href="https://docs.github.com/en/copilot/tutorials/customize-code-review" target="_blank">Using custom instructions to unlock the power of Copilot code review</a>&mdash;GitHub Docs
- <a href="https://code.claude.com/docs/en/code-review" target="_blank">Code Review</a>&mdash;Claude Code documentation
- <a href="https://graphite.com/guides/ai-code-review-implementation-best-practices" target="_blank">AI code review implementation and best practices</a>&mdash;Graphite
- <a href="https://addyosmani.com/blog/ai-coding-workflow/" target="_blank">My LLM coding workflow going into 2026</a>&mdash;Addy Osmani
- <a href="https://www.sonarsource.com/blog/state-of-code-developer-survey-report-the-current-reality-of-ai-coding/" target="_blank">State of Code Developer Survey report</a>&mdash;Sonar, January 2026
- <a href="https://leaddev.com/the-ai-code-review-report-2026/" target="_blank">The AI Code Review Report 2026</a>&mdash;LeadDev

[^1]: <a href="https://www.sonarsource.com/blog/state-of-code-developer-survey-report-the-current-reality-of-ai-coding/" target="_blank">State of Code Developer Survey report: The current reality of AI coding</a>, Sonar, January 8, 2026.
[^2]: <a href="https://leaddev.com/the-ai-code-review-report-2026/" target="_blank">The AI Code Review Report 2026</a>, LeadDev, produced with CodeRabbit.
[^3]: <a href="https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review" target="_blank">Using GitHub Copilot code review</a>, GitHub Docs.
[^4]: <a href="https://code.claude.com/docs/en/code-review" target="_blank">Code Review</a>, Claude Code documentation.
[^5]: <a href="https://docs.github.com/en/copilot/tutorials/customize-code-review" target="_blank">Using custom instructions to unlock the power of Copilot code review</a>, GitHub Docs.
[^6]: <a href="https://google.github.io/eng-practices/review/reviewer/looking-for.html" target="_blank">What to look for in a code review</a>, Google Engineering Practices.



*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
