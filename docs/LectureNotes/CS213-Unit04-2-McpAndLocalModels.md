---
title: MCP and Local Models
description: How the Model Context Protocol builds on function calling, and how to use MCP servers with local models.
keywords: MCP, Model Context Protocol, MCP server, MCP client, tools, local model
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>MCP and Local Models</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Review of MCP

- Hosts, clients, servers, and tools (see <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit09-1-MCP.html" target="_blank">Model Context Protocol</a> in the CS 212 notes)
- How MCP relates to function calling: MCP supplies the tools, function calling uses them

## Writing an MCP Server

- The Python MCP SDK and FastMCP
- Tools, resources, and prompts
- Testing a server with the MCP Inspector

## Writing an MCP Client for Your App

- Connecting to a server over stdio
- Turning the server's tool list into tool definitions for the model
- Running tool calls through the client

## Local Models as the Brain

- Using MCP servers from LM Studio and other local hosts
- Using a local model in your own MCP client
- How many tools a small model can handle

## MCP Security

- Only install servers you trust
- What a server can do on your computer
- Remote servers and authentication

## References

- <a href="https://modelcontextprotocol.io/docs/getting-started/intro" target="_blank">Introduction to MCP</a>&mdash;modelcontextprotocol.io
- <a href="https://modelcontextprotocol.io/docs/develop/build-server" target="_blank">Build an MCP server</a>&mdash;modelcontextprotocol.io
- <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit09-1-MCP.html" target="_blank">Model Context Protocol</a>&mdash;CS 212 lecture notes
- <a href="https://github.com/modelcontextprotocol/python-sdk" target="_blank">MCP Python SDK</a>&mdash;GitHub repository
- <a href="https://lmstudio.ai/docs/app/mcp" target="_blank">Use MCP servers</a>&mdash;LM Studio


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
