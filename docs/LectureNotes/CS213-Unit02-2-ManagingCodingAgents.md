---
title: Managing a Coding Agent
description: How to direct a coding agent: instructions files, planning, small tasks, testing, and reviewing its work.
keywords: Coding agent, AGENTS.md, CLAUDE.md, prompt, testing, code review, git
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Managing a Coding Agent</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Giving Good Instructions

- Describe the goal, the constraints, and how you'll know it's done
- Break large jobs into small, checkable tasks
- Ask for a plan first, then approve it before the agent writes code

## Project Instruction Files

- `AGENTS.md`, `CLAUDE.md`, and similar files: what goes in them
- Coding style, how to run the tests, what not to touch
- Example instruction file for a Python project

## Tests as the Agent's Guide

- Write or ask for tests first, then let the agent make them pass
- Running tests with `pytest`
- Watch for an agent that changes the tests instead of the code

## Using Git with an Agent

- Commit before you start, so you can undo a bad change
- Read the diff of every change before you accept it
- Small commits with clear messages

## Reviewing an Agent's Work

- Does it do what was asked, and only that?
- Can you explain every line? If not, ask the agent, or rewrite it
- Checklist for reviewing AI-written code

## Demo

- Live demo: building a small feature with a coding agent, from plan to commit

## References

- <a href="https://agents.md/" target="_blank">AGENTS.md</a>
- <a href="https://docs.pytest.org/en/stable/" target="_blank">pytest documentation</a>
- <a href="https://en.wikipedia.org/wiki/Test-driven_development" target="_blank">Test-driven development</a>&mdash;Wikipedia
- <a href="https://git-scm.com/book/en/v2" target="_blank">Pro Git</a>&mdash;Scott Chacon and Ben Straub
- <a href="https://lcc-cit.github.io/CS212-CourseMaterials/Labs/CodeReviewProcedure.html" target="_blank">Code review procedure</a>&mdash;CS 212 labs


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
