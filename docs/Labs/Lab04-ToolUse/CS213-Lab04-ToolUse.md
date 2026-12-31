---
title: "Lab 4: Tool Use and MCP"
description: Write a tool-calling program, connect a small MCP server to LM Studio, and compare how well local and cloud models use tools.
keywords: Function calling, tool use, MCP, LM Studio, local model
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 4: Tool Use and MCP</h1>

<h2>Lab Instructions</h2>

- [Objectives](#objectives)
- [Before You Start](#before-you-start)
- [Part 1: Function Calling](#part-1-function-calling)
- [Part 2: An MCP Server](#part-2-an-mcp-server)
- [Part 3: Compare Models](#part-3-compare-models)
- [Write Your Report](#write-your-report)
- [Submitting Your Lab Work on Canvas](#submitting-your-lab-work-on-canvas)
- [Grading Criteria](#grading-criteria)
- [Troubleshooting](#troubleshooting)
- [Reference](#reference)

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Write the tool-calling loop with the OpenAI SDK.
- Write a small MCP server in Python and connect it to an MCP host.
- Compare how well a local model and a cloud model use your tools.

## Before You Start

- Read the lecture notes, [Function Calling](../../LectureNotes/CS213-Unit04-1-FunctionCalling.md) and [MCP and Local Models](../../LectureNotes/CS213-Unit04-2-McpAndLocalModels.md).
- Use a local model that is good at tool use. Many small models aren't. <!-- TODO: list models that were tested on student laptops -->
- Use only MCP servers that you write yourself, or ones on the approved list. <!-- TODO: approved list -->

## Part 1: Function Calling

- Write two or three Python functions for the model to use <!-- TODO: suggest functions -->
- Write the tool-calling loop with the OpenAI SDK, using LM Studio's server
- Run the same program with a cloud model
- Optional: try the shortcut, `.act()` in LM Studio's Python library

## Part 2: An MCP Server

- Turn your functions into a small MCP server with the Python MCP SDK
- Test it with the MCP Inspector
- Connect it to LM Studio by editing `mcp.json`, and use it in a chat

## Part 3: Compare Models

- Give each model the same set of prompts
- Record whether it chose the right tool, sent valid arguments, and used the result correctly

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **My Tools**: what each tool does
1. **Local vs. Cloud**: a table of results from Part 3
1. **Problems**: what went wrong with tool calls, and what you changed
1. **Safety**: what your tools can do, and how you limited it

## Submitting Your Lab Work on Canvas

This lab follows the weekly cycle in the syllabus:

- **Beta version:** share it with your lab partner on Discord by Saturday, 1/30.
- **Code review:** review your lab partner's beta version and submit the review by Tuesday, 2/2. See the <a href="https://lcc-cit.github.io/CS212-CourseMaterials/Labs/CodeReviewProcedure.html" target="_blank">code review procedure</a>.
- **Production version:** submit it by Thursday, 2/4.

Submit a link to your GitHub repository, or a zip file of your project folder without the `.venv` folder. Files to include:

- Your tool-calling program and MCP server
- Your `mcp.json` (without any API keys)
- A screenshot of LM Studio using your MCP server
- `README.md` with your report
- `pyproject.toml` and `uv.lock`, made by `uv`

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| Tool-calling loop works with a local model | 10 |
| MCP server works in an MCP host | 10 |
| Comparison of local and cloud models | 10 |
| Report | 10 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| The model never calls a tool | Improve the tool descriptions, or try a model trained for tool use. |
| The model calls a tool that doesn't exist | Check for this in your loop and send back an error message. |
| LM Studio doesn't show your MCP server | Check the path and JSON format in `mcp.json`, and restart LM Studio. |

## Reference

- <a href="https://lmstudio.ai/docs/developer/openai-compat/tools" target="_blank">Tool use</a>&mdash;LM Studio
- <a href="https://lmstudio.ai/docs/python/agent/act" target="_blank">The .act() call</a>&mdash;LM Studio Python library
- <a href="https://lmstudio.ai/docs/app/mcp" target="_blank">Use MCP servers</a>&mdash;LM Studio
- <a href="https://modelcontextprotocol.io/docs/develop/build-server" target="_blank">Build an MCP server</a>&mdash;modelcontextprotocol.io


*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
