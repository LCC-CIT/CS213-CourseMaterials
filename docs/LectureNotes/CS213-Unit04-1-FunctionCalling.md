---
title: Function Calling
description: How LLM tool use works in the chat completion API: tool definitions, tool calls, and returning results.
keywords: Function calling, tool use, tool calls, JSON schema, chat completion API
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Function Calling</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## What Tool Use Is

- An LLM can't run code, but it can ask your program to
- Examples: look up the weather, query a database, do exact math

## The Tool Calling Loop

- 1. Your program sends the messages and a list of tool definitions
- 2. The model answers with a tool call: a function name and arguments
- 3. Your program runs the function and sends back the result
- 4. The model uses the result to answer, or asks for another tool
- Diagram of the loop <!-- TODO: Mermaid diagram -->

## Defining Tools

- Name, description, and a JSON schema for the parameters
- Why good descriptions matter
- Generating schemas from Python functions

## Code Example

- A complete tool-calling program with the OpenAI SDK
- Running the same program against a local server and a cloud model

## Tool Use with Local Models

- Which local models are trained for tool use
- Common problems: made-up tools, bad JSON, calling tools when not needed
- How LM Studio, Ollama, and Jan support tool calls

## Safety

- Check arguments before running a tool
- Ask the user before tools that change things
- Prompt injection through tool results

## References

- <a href="https://developers.openai.com/api/docs/guides/function-calling" target="_blank">Function calling</a>&mdash;OpenAI
- <a href="https://docs.ollama.com/capabilities/tool-calling" target="_blank">Tool calling</a>&mdash;Ollama
- <a href="https://lmstudio.ai/docs/developer/openai-compat/tools" target="_blank">Tool use</a>&mdash;LM Studio


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
