---
title: MCP and Local Models
description: "MCP beyond the CS 212 weather tutorial: resources and prompts, remote servers over Streamable HTTP, clients that use several servers, and MCP security, with local models."
keywords: MCP, Model Context Protocol, MCP server, MCP client, tools, local model
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>MCP and Local Models</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Review from CS 212

- Hosts, clients, servers, and tools; JSON-RPC over stdio (see <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit09-1-MCP.html" target="_blank">Model Context Protocol</a>)
- The weather server and client you built in CS 212 Lab 8

## More Than Tools

- Resources: data the host or model can read, such as files or records
- Prompts: templates the user can pick in the host
- Elicitation: a server asking the user for more information
- Choosing between a tool, a resource, and a prompt

## Remote Servers

- Streamable HTTP instead of stdio
- Running an MCP server on another computer, such as the class workstations
- Authorization: how remote servers check who is calling

## A Client for Several Servers

- Combining tool lists from more than one server
- Name clashes and how many tools a small model can handle
- Connecting your client from week 4's first session to MCP servers

## MCP Servers You Can Use

- GitHub's MCP server (the github/github-mcp-server repository)
  - GitHub's official server: lets an AI app read repositories and manage issues, pull requests, and Actions
  - Remote, hosted by GitHub, or local, run with Docker or a binary
  - Toolsets limit what it exposes, such as only `repos`, `issues`, and `pull_requests`
  - Read-only mode (`--read-only`) turns off every tool that changes anything
  - Signs in with OAuth or a personal access token; give the token only the access it needs
  - Example: an agent reads an issue and the pull request for it, as in Lab 2
- The MCP reference servers (the modelcontextprotocol/servers repository)
  - A few small servers kept by the MCP project as examples: Everything, Fetch, Filesystem, Git, Memory, Sequential Thinking, and Time
  - Good code to read before you write your own server
  - Older servers, including an earlier GitHub server, have moved to an archive; use GitHub's own server instead
- Finding other servers: the MCP Registry, and how to judge whether a server is trustworthy

## MCP with Local Models

- LM Studio as an MCP host (`mcp.json`)
- Your own client using a local model
- Testing servers with the MCP Inspector

## MCP Security

- Tool descriptions are untrusted: tool poisoning and prompt injection
- Only install servers you trust; what a server can do on your computer
- Asking the user before a tool runs

## References

- <a href="https://modelcontextprotocol.io/specification/latest" target="_blank">MCP specification</a>&mdash;modelcontextprotocol.io
- <a href="https://github.com/modelcontextprotocol/python-sdk" target="_blank">MCP Python SDK</a>&mdash;GitHub repository
- <a href="https://lmstudio.ai/docs/app/mcp" target="_blank">Use MCP servers</a>&mdash;LM Studio
- <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit09-1-MCP.html" target="_blank">Model Context Protocol</a>&mdash;CS 212 lecture notes
- <a href="https://github.com/github/github-mcp-server" target="_blank">GitHub MCP Server</a>&mdash;GitHub repository
- <a href="https://github.com/modelcontextprotocol/servers" target="_blank">MCP reference servers</a>&mdash;GitHub repository


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
