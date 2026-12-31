---
title: Integrating Local Inference into an App
description: How an app uses a local model through a local server: errors, streaming, structured output, and conversation history.
keywords: Local inference, OpenAI SDK, streaming, structured output, JSON, LM Studio, Ollama, Jan
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Integrating Local Inference into an App</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Review

- Calling a local server with the OpenAI SDK (see [Intro to Using Local Models](CS213-Unit01-1-LocalModels.md#calling-a-local-model-from-a-program))

## Designing an App Around a Local Model

- Where the model runs: the user's computer, or a server on your network
- Which model: let the user choose, or ship with a default
- Configuration: server address and model name in a settings file, not in the code

## Handling Problems

- The server isn't running, or the model isn't loaded
- The first answer is slow while the model loads
- Timeouts and retries
- Telling the user what's wrong in plain words

## Streaming Responses

- Why streaming makes a slow model feel faster
- `stream=True` and reading chunks
- Streaming in a command-line app and in a GUI or web app

## Structured Output

- Asking for JSON so your program can use the answer
- JSON schema and response formats; which local servers support them
- Checking the output and what to do when it's wrong

## Conversation History and Context

- Keeping the message list, and the cost of a long context
- Context length settings on a local server

## References

- <a href="https://lmstudio.ai/docs/developer" target="_blank">LM Studio developer documentation</a>
- <a href="https://docs.ollama.com/" target="_blank">Ollama documentation</a>
- <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html" target="_blank">Chat Completion API</a>&mdash;CS 212 lecture notes
- <a href="https://developers.openai.com/api/docs/guides/streaming-responses" target="_blank">Streaming API responses</a>&mdash;OpenAI
- <a href="https://developers.openai.com/api/docs/guides/structured-outputs" target="_blank">Structured model outputs</a>&mdash;OpenAI
- <a href="https://lmstudio.ai/docs/developer/openai-compat/structured-output" target="_blank">Structured output</a>&mdash;LM Studio


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
