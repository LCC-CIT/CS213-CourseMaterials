---
title: AI-Assisted and Agentic Coding
description: What agentic coding is, how coding agents work, and how they differ from AI code completion and chat.
keywords: Agentic coding, coding agent, AI-assisted coding, Claude Code, Copilot, Codex, Gemini CLI
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>AI-Assisted and Agentic Coding</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## From Autocomplete to Agents

- Review of AI-assisted coding from CS 212: code completion and chat (see <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit07-2-AI-AssistedCoding.html" target="_blank">AI-Assisted Coding</a> in the CS 212 notes)
- Levels of help
  - Completion: suggests the next lines
  - Chat: answers questions and writes code you paste in
  - Agent: plans, edits files, runs commands and tests, and repeats until done
- What makes it *agentic*: a loop of plan, act, observe, and repeat

## How a Coding Agent Works

- An LLM plus tools: read and write files, search, run shell commands, run tests
- The agent loop: the model asks for a tool, the harness runs it, the result goes back to the model
- Context: what the agent can see (files, errors, instructions) and the limits of the context window
- Permissions: which actions need your approval

## Coding Agents You Can Use

- Terminal agents: Claude Code, Codex CLI, Gemini CLI
- Editor agents: GitHub Copilot agent mode in VS Code, Cursor
- Cloud agents that work on a repository and open a pull request
- Free and student options <!-- TODO: list the ones students will use in Lab 2 -->
- Using a local model with a coding agent
  - Claude Code can use LM Studio's server, which accepts Anthropic's API format
  - It needs a long context (25,000 tokens or more), a model that is good with tools, and a fast computer
  - On most student laptops it's too slow; a shared model on a workstation may work

## Strengths and Weaknesses

- Good at: boilerplate, tests, refactoring, explaining unfamiliar code, small well-defined features
- Weak at: vague requirements, large designs, knowing when it's wrong
- Common failures: invented APIs, tests changed to pass, changes outside the task

## Social and Ethical Issues

- You are responsible for code you submit, whoever wrote it
- Security: running commands an agent suggests, secrets in prompts
- Licensing and attribution of generated code
- What agentic coding means for learning to program and for jobs

## References

- <a href="https://agents.md/" target="_blank">AGENTS.md</a>
- <a href="https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode" target="_blank">Work with chat messages and responses</a>&mdash;GitHub Copilot in VS Code documentation
- <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit07-2-AI-AssistedCoding.html" target="_blank">AI-Assisted Coding</a>&mdash;CS 212 lecture notes
- <a href="https://en.wikipedia.org/wiki/Vibe_coding" target="_blank">Vibe coding</a>&mdash;Wikipedia
- <a href="https://en.wikipedia.org/wiki/Slopsquatting" target="_blank">Slopsquatting</a>&mdash;Wikipedia
- <a href="https://github.com/google-gemini/gemini-cli" target="_blank">Gemini CLI</a>&mdash;GitHub repository
- <a href="https://github.com/openai/codex" target="_blank">Codex CLI</a>&mdash;GitHub repository


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
