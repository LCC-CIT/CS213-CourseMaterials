---
title: Function Calling
description: "Writing the tool-calling loop yourself: tool definitions, multi-step and parallel tool calls, validating arguments, and measuring how well a model uses tools."
keywords: Function calling, tool use, tool calls, JSON schema, chat completion API
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Function Calling</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Review from CS 212

- In the CS 212 MCP lab, the host or the tutorial's client ran the tool calls for you (see <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit09-1-MCP.html" target="_blank">Model Context Protocol</a>)
- The idea: the model replies with a tool call, the program runs it, and the result goes back
- This week you write that loop yourself, which is what an agent harness does

## Writing the Loop

- Tool definitions: name, description, and a JSON schema for the parameters
- Generating schemas from Python functions and type hints
- The loop: send, check for tool calls, run them, send results, and repeat
- Stopping rules: a final answer, a step limit, or an error
- Code walkthrough with the OpenAI SDK against a local server

## Beyond One Tool Call

- Several tool calls in one reply (parallel calls)
- Multi-step tasks where each result decides the next call
- `tool_choice`: letting the model decide, requiring a tool, or turning tools off
- Returning errors to the model so it can try again

## How Local Models See Tools

- The chat template turns your tool list into text the model was trained on
- Why some small models are good at tools and others aren't
- Common problems: made-up tools, bad arguments, and calling tools when not needed
- LM Studio's `.act()`: a shortcut that runs the loop for you

## Measuring Tool Use

- A small test set: did the model pick the right tool, with valid arguments?
- Public benchmarks such as the Berkeley Function Calling Leaderboard

## Safety

- Validate arguments before running a tool
- Ask the user before tools that change things
- Prompt injection through tool results

## References

- <a href="https://developers.openai.com/api/docs/guides/function-calling" target="_blank">Function calling</a>&mdash;OpenAI
- <a href="https://lmstudio.ai/docs/developer/openai-compat/tools" target="_blank">Tool use</a>&mdash;LM Studio
- <a href="https://lmstudio.ai/docs/python/agent/act" target="_blank">The .act() call</a>&mdash;LM Studio Python library
- <a href="https://docs.ollama.com/capabilities/tool-calling" target="_blank">Tool calling</a>&mdash;Ollama
- <a href="https://gorilla.cs.berkeley.edu/leaderboard.html" target="_blank">Berkeley Function Calling Leaderboard</a>&mdash;UC Berkeley


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
