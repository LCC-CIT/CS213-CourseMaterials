---
title: Running a Model Inside Your App
description: Loading a model inside your own program instead of calling a server, and how to ship an app that uses a local model.
keywords: llama-cpp-python, Ollama Python library, Foundry Local, embedded inference, packaging
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Running a Model Inside Your App</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Server or Library?

- Calling a separate server vs. loading the model in your own process
- Pros and cons: setup for the user, memory use, startup time, control

## Libraries for Local Inference

- `llama-cpp-python`: llama.cpp from Python, with an OpenAI-style API
- The Ollama Python library
- Foundry Local SDK
- Example: the same prompt with each approach

## Getting the Model to the User

- Download on first run vs. ship it with the app
- Model licenses and redistribution
- Checking that the user's computer has enough memory

## Local First, Cloud as Backup

- Falling back to a cloud model when a local one isn't available
- Being clear with users about when their data leaves their computer
- Preview: model routers in week 6

## Demo

- Live demo: turning the week 1 script into a small app

## References

- <a href="https://github.com/abetlen/llama-cpp-python" target="_blank">llama-cpp-python</a>&mdash;GitHub repository
- <a href="https://github.com/ollama/ollama-python" target="_blank">Ollama Python library</a>&mdash;GitHub repository
- <a href="https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local" target="_blank">What is Foundry Local?</a>&mdash;Microsoft


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
