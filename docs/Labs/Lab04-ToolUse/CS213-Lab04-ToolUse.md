---
title: "Lab 4: Tool Use and MCP"
description: Write your own tool-calling loop, build an MCP server with tools, a resource, and a prompt over Streamable HTTP, and measure how well local and cloud models use tools.
keywords: Function calling, tool use, MCP, LM Studio, local model
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 4: Tool Use and MCP</h1>

<h2>Lab Instructions</h2>

[TOC]

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Write a multi-step tool-calling loop yourself, without a framework.
- Build an MCP server with tools, a resource, and a prompt, and run it over Streamable HTTP.
- Connect your loop to MCP servers, and to LM Studio as a host.
- Measure how well a local model and a cloud model use your tools.

## Before You Start

- Read the lecture notes, [Function Calling](../../LectureNotes/CS213-Unit04-1-FunctionCalling.md) and [MCP and Local Models](../../LectureNotes/CS213-Unit04-2-McpAndLocalModels.md).
- Optional: look at the example for this unit, [Equipment Desk](../../Examples/Unit04-EquipmentDesk/README.md). It has a tool-calling loop and two MCP servers.
- Review <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit09-1-MCP.html" target="_blank">Model Context Protocol</a> from CS 212. In CS 212 Lab 8 you built a weather server and client from a tutorial. This lab goes further.
- Use a local model that is good at tool use. Many small models aren't. <!-- TODO: list models that were tested on student laptops -->
- Use only MCP servers that you write yourself, or ones on the approved list. <!-- TODO: approved list -->

## Part 1: Write the Tool-Calling Loop

- Write three or more Python functions for the model to use <!-- TODO: suggest functions, such as a course schedule lookup -->
- Generate their tool definitions from the functions' type hints
- Write the loop with the OpenAI SDK: parallel calls, multi-step tasks, a step limit, and errors sent back to the model
- Validate arguments before running a tool
- Compare your loop with LM Studio's `.act()`

## Part 2: Build an MCP Server

- Move your functions into an MCP server with the Python MCP SDK
- Add a resource and a prompt
- Run it over Streamable HTTP, and test it with the MCP Inspector

## Part 3: Connect Everything

- Make your loop an MCP client that uses your server and one more server
- Add your server to LM Studio in `mcp.json`, and use it in a chat

## Part 4: Measure Tool Use

- Write 15 prompts with the tool calls you expect
- Run them with a local model and a cloud model, and record whether each picked the right tool, sent valid arguments, and finished the task

## Part 5 (Optional): Use GitHub's MCP Server

- Add <a href="https://github.com/github/github-mcp-server" target="_blank">GitHub's MCP server</a> to LM Studio in read-only mode, with only the `repos` and `issues` toolsets
- Use a personal access token that can only read your own repositories, and keep it out of anything you submit
- Ask the model about the issues in your Lab 2 repository, and check its answers on GitHub

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **My Tools**: what each tool, resource, and prompt does
1. **My Loop**: how it handles parallel calls, errors, and the step limit, and how it compares with `.act()`
1. **Results**: a table comparing the local and cloud models
1. **Security**: what your tools can do, and how you limited it

## Submitting Your Lab Work on Canvas

This lab follows the weekly cycle in the syllabus:

- **Beta version:** by Saturday, 1/30, finish the whole lab, and then share a link to your GitHub repository in your team's Discord channel. Everyone does the same lab, so <u>don't share your work until it's complete</u>. It can still have bugs.
- **Code review:** fill out the "Beta" column of the [code review form](../CS213_CodeReviewForm.docx) for your lab partner's work, and submit it by Tuesday, 2/2. See [Getting and Giving a Peer/Code Review](../../CS213_GettingStartedGuide.md#getting-and-giving-a-peercode-review) in the Getting Started Guide.
- **Production version:** fill out the "Prod." column of the review you received, and put the form in your repository. Submit a link to the repository by Thursday, 2/4.

Submit a link to your GitHub repository, not a zip file. If the repository is private, add your instructor and lab partner as collaborators. Don't put the `.venv` folder in the repository. Files to include:

- Your tool-calling loop and MCP server
- Your test prompts and results
- Your `mcp.json` (without any API keys)
- A screenshot of LM Studio using your MCP server
- `README.md` with your report
- `pyproject.toml` and `uv.lock`, made by `uv`

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| Tool-calling loop with parallel calls, multi-step tasks, and errors | 12 |
| MCP server with tools, a resource, and a prompt over Streamable HTTP | 10 |
| Client uses two servers, and LM Studio uses yours | 6 |
| Measurement of local vs. cloud tool use | 6 |
| Report | 6 |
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
