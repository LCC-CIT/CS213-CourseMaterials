---
title: "Lab 2: Agentic Coding"
description: Use a coding agent to plan, write, and test a small Python project, and review its work.
keywords: Agentic coding, coding agent, AGENTS.md, pytest, git
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 2: Agentic Coding</h1>

<h2>Lab Instructions</h2>

- [Objectives](#objectives)
- [Before You Start](#before-you-start)
- [Part 1: Set Up Your Project](#part-1-set-up-your-project)
- [Part 2: Plan with the Agent](#part-2-plan-with-the-agent)
- [Part 3: Build and Test](#part-3-build-and-test)
- [Part 4: Review and Fix](#part-4-review-and-fix)
- [Write Your Report](#write-your-report)
- [Submitting Your Lab Work on Canvas](#submitting-your-lab-work-on-canvas)
- [Grading Criteria](#grading-criteria)
- [Troubleshooting](#troubleshooting)
- [Reference](#reference)

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Set up a coding agent and give it a project instruction file.
- Direct an agent to plan, write, and test a small program.
- Review an agent's changes and fix what it gets wrong.
- Explain what the agent did well and where it needed help.

## Before You Start

- Read the lecture notes, [AI-Assisted and Agentic Coding](../../LectureNotes/CS213-Unit02-1-AgenticCoding.md) and [Managing a Coding Agent](../../LectureNotes/CS213-Unit02-2-ManagingCodingAgents.md).
- Have `uv` and `git` installed, and a GitHub account.
- Choose a coding agent. <!-- TODO: list the agents students can use, and whether they need a paid plan -->
- A local model on a typical student laptop is probably too slow and not reliable enough with tools for a coding agent. Use a cloud model, or a shared model on the class's DGX Spark workstations if one is available. <!-- TODO: decide -->

## Part 1: Set Up Your Project

- Make a new project folder with `uv init`, and commit it to a new GitHub repository
- Install the coding agent, and work only in this practice folder
- Leave the agent's permission prompts on
- Write an `AGENTS.md` file: what the project is, how to run it, how to run the tests, and the coding style

## Part 2: Plan with the Agent

- Project idea <!-- TODO: give students a small project, or a list to choose from -->
- Ask the agent for a plan before it writes code
- Change the plan if needed, and save it in the repository

## Part 3: Build and Test

- Have the agent write tests with `pytest`, then the code
- Work in small steps, and commit after each one
- Read every diff before you accept it
- Keep a log of your prompts and what the agent did

## Part 4: Review and Fix

- Run the tests and the program yourself
- Find at least one mistake or weak spot in the agent's code, and fix it, with or without the agent
- Make sure you can explain every part of the code

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **My Agent and Setup**: which agent and model you used, and your `AGENTS.md`
1. **How It Went**: what the agent did well, and where it needed help
1. **What I Fixed**: the mistake you found and how you fixed it
1. **Reflection**: when you would and wouldn't use a coding agent

## Submitting Your Lab Work on Canvas

This lab follows the weekly cycle in the syllabus:

- **Beta version:** share it with your lab partner on Discord by Saturday, 1/16.
- **Code review:** review your lab partner's beta version and submit the review by Tuesday, 1/19. See the <a href="https://lcc-cit.github.io/CS212-CourseMaterials/Labs/CodeReviewProcedure.html" target="_blank">code review procedure</a>.
- **Production version:** submit it by Thursday, 1/21.

Submit a link to your GitHub repository, or a zip file of your project folder without the `.venv` folder. Files to include:

- Your project code and tests
- `AGENTS.md` and the saved plan
- Your prompt log
- `README.md` with your report
- `pyproject.toml` and `uv.lock`, made by `uv`

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| `AGENTS.md` and plan | 6 |
| Working program that meets the requirements | 10 |
| Tests that pass and check the important behavior | 8 |
| Git history with small commits | 4 |
| Prompt log and report | 12 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| The agent keeps changing files you didn't ask about | Make the task smaller, and add a rule to `AGENTS.md`. |
| The agent changes the tests so they pass | Undo the change with git, and tell the agent not to edit the tests. |
| You ran out of free usage | <!-- TODO --> |

## Reference

- <a href="https://agents.md/" target="_blank">AGENTS.md</a>
- <a href="https://docs.pytest.org/en/stable/" target="_blank">pytest documentation</a>
- <a href="https://lmstudio.ai/docs/integrations/claude-code" target="_blank">Using Claude Code with LM Studio</a>&mdash;LM Studio


*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
