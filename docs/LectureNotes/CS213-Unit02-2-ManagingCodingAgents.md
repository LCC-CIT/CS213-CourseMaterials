---
title: Managing a Coding Agent
description: Using coding agents on an existing codebase, in parallel, and in a team workflow with pull requests and continuous integration.
keywords: Coding agent, AGENTS.md, CLAUDE.md, prompt, testing, code review, git
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Managing a Coding Agent</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Review from CS 212

- Plan first, one task per session, commit often, and review the tests (see <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit07-2-AI-AssistedCoding.html" target="_blank">AI-Assisted Coding</a>)
- In CS 212 you started a new app. This week the code already exists, and the agent has to fit in

## Working on an Existing Codebase

- Having the agent explore and explain unfamiliar code before it changes anything
- Writing an instruction file for code someone else wrote
- Making small changes that follow the existing design
- Characterization tests: pin down what the code does now before you change it

## Context Engineering

- What goes in the context and what stays out
- Long sessions vs. fresh sessions, compaction, and handing off a task in a written plan
- Giving the agent the right files, docs, and error messages

## Running Agents in Parallel

- Separate branches in separate folders with `git worktree`
- Splitting a job so that two agents don't edit the same files
- Merging their work and resolving conflicts

## Agents in a Team Workflow

- Issue, branch, pull request, review, merge
- Continuous integration with GitHub Actions: tests, linter, and type checker on every push
- A second agent, or a fresh session, as a pull request reviewer
- Cloud agents that take an issue and open a pull request

## Measuring the Work

- Tokens and cost per task
- How often the agent's change passed review the first time

## Demo

- Live demo: adding a feature to an existing open-source project, from issue to merged pull request

## References

- <a href="https://git-scm.com/docs/git-worktree" target="_blank">git worktree</a>&mdash;Git documentation
- <a href="https://docs.github.com/en/actions" target="_blank">GitHub Actions documentation</a>&mdash;GitHub
- <a href="https://agents.md/" target="_blank">AGENTS.md</a>
- <a href="https://en.wikipedia.org/wiki/Test-driven_development" target="_blank">Test-driven development</a>&mdash;Wikipedia
- <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit07-2-AI-AssistedCoding.html" target="_blank">AI-Assisted Coding</a>&mdash;CS 212 lecture notes


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
