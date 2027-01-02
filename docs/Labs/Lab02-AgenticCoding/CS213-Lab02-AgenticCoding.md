---
title: "Lab 2: Agentic Coding on an Existing Codebase"
description: Use a coding agent to add a feature to code you didn't write, with an issue, a pull request, continuous integration, and an agent review.
keywords: Agentic coding, coding agent, existing codebase, pull request, GitHub Actions, git worktree
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 2: Agentic Coding on an Existing Codebase</h1>

<h2>Lab Instructions</h2>

[TOC]

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Configure a coding agent's permissions, instruction file, and one custom command or hook.
- Use an agent to understand and change code you didn't write.
- Work through an issue, a branch, and a pull request, with tests and a linter running in GitHub Actions.
- Have a second agent session review the pull request, and decide which findings matter.

## Before You Start

- Read the lecture notes, [AI-Assisted and Agentic Coding](../../LectureNotes/CS213-Unit02-1-AgenticCoding.md) and [Managing a Coding Agent](../../LectureNotes/CS213-Unit02-2-ManagingCodingAgents.md).
- Optional: look at the example for this unit, [Recipe Box](../../Examples/Unit02-RecipeBox/README.md). It follows one change to an existing app from the issue to the review.
- Review <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit07-2-AI-AssistedCoding.html" target="_blank">AI-Assisted Coding</a> from CS 212. In CS 212 Lab 6 you built a new app with an AI assistant. In this lab the code already exists.
- Have `uv`, `git`, and a GitHub account.
- Choose a coding agent that runs in the terminal or as an agent in your editor. <!-- TODO: list the agents students can use, and whether they need a paid plan -->
- A local model on a typical student laptop is probably too slow for a coding agent. Instead, use a small model on <a href="https://openrouter.ai/" target="_blank">OpenRouter</a> or a similar LLM API service. See the next section. If you already have a plan for a coding agent, you can use that.

### Using Claude Code with a Small Model on OpenRouter

These steps use Gemma 4 26B A4B, a larger member of the model family you used in Lab 1. <!-- TODO: test this model on the Study Planner issues -->

1. Install <a href="https://code.claude.com/docs/en/overview" target="_blank">Claude Code</a>, if you don't have it.

2. Sign in to OpenRouter and create an API key for this lab. Give the key a low credit limit, such as $2, so that a mistake can't cost much.

3. Open a terminal in your project folder and enter these commands, with your own key. They only affect this terminal window, so you'll need to enter them again if you open a new one.

   On macOS or Linux:

   ```bash
   export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
   export ANTHROPIC_AUTH_TOKEN="your-openrouter-key"
   export ANTHROPIC_API_KEY=""
   export ANTHROPIC_DEFAULT_HAIKU_MODEL="google/gemma-4-26b-a4b-it"
   export CLAUDE_CODE_SUBAGENT_MODEL="google/gemma-4-26b-a4b-it"
   claude --model google/gemma-4-26b-a4b-it
   ```

   On Windows, in PowerShell:

   ```powershell
   $env:ANTHROPIC_BASE_URL = "https://openrouter.ai/api"
   $env:ANTHROPIC_AUTH_TOKEN = "your-openrouter-key"
   $env:ANTHROPIC_API_KEY = ""
   $env:ANTHROPIC_DEFAULT_HAIKU_MODEL = "google/gemma-4-26b-a4b-it"
   $env:CLAUDE_CODE_SUBAGENT_MODEL = "google/gemma-4-26b-a4b-it"
   claude --model google/gemma-4-26b-a4b-it
   ```

   - The address ends in `/api`, not `/api/v1`.
   - The Haiku and subagent settings keep Claude Code from using a more expensive model for small jobs and subagents.

4. In Claude Code, enter `/status`. The base URL should be `https://openrouter.ai/api`. If it shows a Claude account instead, enter `/logout`, quit, and start Claude Code again.

5. Ask a question about the code, then check the <a href="https://openrouter.ai/activity" target="_blank">Activity page</a> on OpenRouter to see which model was used and what it cost.

Things to know:

- <u>Never put your API key in a file in your repository.</u>
- Your prompts and the code the agent reads are sent to OpenRouter and the company that runs the model. That's fine for this lab, but don't do it with private code.
- This model cost about 2 cents per million input tokens and 9 cents per million output tokens when this was written. Check the current price on OpenRouter.
- There is also a free version, `google/gemma-4-26b-a4b-it:free`. Free models are limited to 50 requests a day unless you have bought at least $10 in credits. An agent makes a request for every step, so you can use up 50 quickly.
- Claude Code is designed for Anthropic's models, and OpenRouter doesn't guarantee that it will work with others. Keep each task small, and if the model has trouble with tools, try another one that supports tool use, such as `qwen/qwen3-coder-30b-a3b-instruct`.
- To use a different service, look for one that accepts Anthropic's API format, or use a coding agent that works with that service.

## Part 1: Set Up the Project and the Agent

- Start from the starter app, [Study Planner](../../Examples/Lab02-StudyPlanner/README.md), a small command-line app with tests, bugs, and missing features
- Open the <a href="https://github.com/LCC-CIT/CS213-Lab02-StudyPlanner" target="_blank">CS213-Lab02-StudyPlanner</a> template repository, click **Use this template**, and make a repository of your own from it
- Copy each issue in `ISSUES.md` into your repository's Issues tab
- Configure the agent's permissions: which commands it may run without asking
- Have the agent explore the code and explain how it's organized, and check its explanation yourself
- Write an `AGENTS.md` for this existing code: layout, how to run the tests, and the design rules you found

## Part 2: Add Continuous Integration

- Add a GitHub Actions workflow that runs the tests and a linter on every push and pull request
- Add one custom command or hook, such as running the tests after each edit

## Part 3: Fix an Issue with the Agent

- Pick one of issues 1 to 4, and create a branch for it
- Before changing anything, have the agent write characterization tests for the code it will touch
- Ask for a plan, approve it, and let the agent work in small commits
- Open a pull request, and make the checks pass

## Part 4: Review

- Start a fresh session, or a different agent, and have it review the pull request
- Decide which review findings are real, fix those, and merge
- Optional: work on a second issue at the same time in a separate `git worktree`

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **My Agent and Setup**: which agent, model, and service you used, your permission settings, and your custom command or hook
1. **Understanding the Code**: what the agent got right and wrong when it explained the code
1. **The Pull Request**: the issue, the plan, and how many tries it took to pass the checks
1. **The Review**: which findings you accepted or rejected, and why
1. **Cost**: tokens or usage for the lab, if your agent shows it

## Submitting Your Lab Work on Canvas

This lab follows the weekly cycle in the syllabus:

- **Beta version:** by Saturday, 1/16, finish the whole lab, and then share a link to your GitHub repository in your team's Discord channel. Everyone does the same lab, so <u>don't share your work until it's complete</u>. It can still have bugs.
- **Code review:** fill out the "Beta" column of the <a href="https://lcc-cit.github.io/CS212-CourseMaterials/Labs/CS212_CodeReviewForm-Generic.docx" target="_blank">code review form</a> for your lab partner's work. By Tuesday, 1/19, share it in your team's Discord channel and submit it to [Lab 2&mdash;Code Review](https://canvas.lanecc.edu/courses/5632/assignments/187115) on Canvas. See [Getting and Giving a Peer/Code Review](../../CS213_GettingStartedGuide.md#getting-and-giving-a-peercode-review) in the Getting Started Guide.
- **Production version:** fill out the "Prod." column of the review you received, and put the form in your repository. By Thursday, 1/21, submit a link to the repository to [Lab 2&mdash;Production Version](https://canvas.lanecc.edu/courses/5632/assignments/187116) on Canvas.

Submit a link to your GitHub repository, not a zip file. If the repository is private, add your instructor and lab partner as collaborators. Don't put the `.venv` folder in the repository. What to include:

- Your code, with the merged pull request and its checks
- `AGENTS.md`, your workflow file, and your custom command or hook
- `README.md` with your report
- The code review form you received from your lab partner

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| Agent configured, with `AGENTS.md` and a custom command or hook | 6 |
| GitHub Actions workflow runs tests and linter | 6 |
| Characterization tests and a working fix for the issue | 12 |
| Pull request reviewed and merged, with findings handled | 6 |
| Report | 10 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| The agent changes files outside the issue | Make the task smaller, and add a rule to `AGENTS.md`. |
| The agent changes the tests so they pass | Undo the change with git, and tell the agent not to edit the characterization tests. |
| The workflow fails on GitHub but the tests pass on your computer | Check the Python version and the install step in the workflow file. |
| You ran out of free usage | Wait until the next day, or switch to the paid version of a small model on OpenRouter. |
| OpenRouter gives a 404 error | Check that `ANTHROPIC_BASE_URL` is `https://openrouter.ai/api`, without `/v1`. |
| The model describes a change but doesn't make it, or its tool calls fail | Ask for one small step at a time. If it keeps happening, try another model that supports tool use. |

## Reference

- <a href="https://docs.github.com/en/actions" target="_blank">GitHub Actions documentation</a>&mdash;GitHub
- <a href="https://git-scm.com/docs/git-worktree" target="_blank">git worktree</a>&mdash;Git documentation
- <a href="https://agents.md/" target="_blank">AGENTS.md</a>
- <a href="https://lmstudio.ai/docs/integrations/claude-code" target="_blank">Using Claude Code with LM Studio</a>&mdash;LM Studio
- <a href="https://openrouter.ai/docs/cookbook/coding-agents/claude-code-integration" target="_blank">Claude Code</a>&mdash;OpenRouter


*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
