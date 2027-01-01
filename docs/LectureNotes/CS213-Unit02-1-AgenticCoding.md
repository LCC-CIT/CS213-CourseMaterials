---
title: AI-Assisted and Agentic Coding
description: "Review of AI-assisted coding from CS 212, then how coding agents work inside: the agent loop, tools, context, and permissions, and how to choose and configure an agent."
keywords: Agentic coding, coding agent, AI-assisted coding, Claude Code, Copilot, Codex, Gemini CLI
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>AI-Assisted and Agentic Coding</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Review from CS 212

- The developer as architect and inspector, the AI as the construction crew (see <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit07-2-AI-AssistedCoding.html" target="_blank">AI-Assisted Coding</a> in the CS 212 notes)
- Specifications, design, small tasks, plan first, spot-checking, and acceptance tests
- Instruction files such as `AGENTS.md`, slopsquatting, and tests that the AI weakens
- This week builds on that: how agents work inside, and how to run them on real projects

## Inside a Coding Agent

- The agent loop: the model asks for a tool, the harness runs it, and the result goes back to the model (the same loop you'll write yourself in week 4)
- Built-in tools: read, edit, search, run commands, fetch web pages
- The system prompt and instruction files the harness loads at the start of every session
- How the harness decides what the model sees: context windows, compaction, and fresh sessions

## Permissions and Sandboxing

- Permission modes: ask every time, allow some commands, plan only
- Allow and deny lists for commands and files
- Sandboxes and containers, and why an agent should never see your secrets
- Prompt injection: when a web page or file tells the agent what to do

## Extending an Agent

- Custom commands and skills: reusable instructions for jobs you do often
- Hooks: run a formatter or the tests automatically after every edit
- Connecting MCP servers to an agent (preview of week 4)
- Subagents: specialized helpers with their own context and tools

## Choosing an Agent

- Terminal agents: Claude Code, Codex CLI, Gemini CLI
- Editor agents: GitHub Copilot agent mode in VS Code, Cursor
- Cloud agents that work on a repository and open a pull request
- Cost: tokens, plans, and how to see what a session used <!-- TODO: list the ones students will use in Lab 2 -->
- Using a local model with a coding agent
  - Claude Code can use LM Studio's server, which accepts Anthropic's API format
  - It needs a long context (25,000 tokens or more), a model that is good with tools, and a fast computer
  - On most student laptops it's too slow
- Using a small cloud model instead of a local one
  - A small open-weight model on OpenRouter, such as Gemma 4 26B A4B, is a good substitute: it's the same kind of model you could run locally on a more powerful computer
  - Claude Code connects to OpenRouter the same way it connects to LM Studio: you change the address, the key, and the model name
  - A similar service will work if it accepts Anthropic's API format. Other agents, such as Codex CLI, have their own settings for this
  - The agent resends the conversation with every step, so one task can use hundreds of thousands of tokens. Small models cost only cents per million tokens; free models have a daily request limit
  - What you give up: your code and prompts go to OpenRouter and the company running the model, so don't use it with private code
  - Small models make more mistakes with tools than the large models coding agents are designed for. Give them smaller tasks and check their work
  - Setup steps are in [Lab 2](../Labs/Lab02-AgenticCoding/CS213-Lab02-AgenticCoding.md#using-claude-code-with-a-small-model-on-openrouter)

## Social and Ethical Issues

- Review: responsibility for your code, security, and jobs (CS 212 week 10)
- New: who is accountable when an agent acts on its own, such as deleting data or pushing code
- Licensing and attribution of generated code

## References

- [Use Claude Code with LM Studio](https://lmstudio.ai/docs/integrations/claude-code)&mdash;LM Studio documentation
- [Claude Code](https://openrouter.ai/docs/cookbook/coding-agents/claude-code-integration)&mdash;OpenRouter documentation
- <a href="https://code.claude.com/docs/en/sub-agents" target="_blank">Create custom subagents</a>&mdash;Claude Code documentation
- <a href="https://github.com/google-gemini/gemini-cli" target="_blank">Gemini CLI</a>&mdash;GitHub repository
- <a href="https://github.com/openai/codex" target="_blank">Codex CLI</a>&mdash;GitHub repository
- <a href="https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode" target="_blank">Work with chat messages and responses</a>&mdash;GitHub Copilot in VS Code documentation
- <a href="https://en.wikipedia.org/wiki/Slopsquatting" target="_blank">Slopsquatting</a>&mdash;Wikipedia
- <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit07-2-AI-AssistedCoding.html" target="_blank">AI-Assisted Coding</a>&mdash;CS 212 lecture notes


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
