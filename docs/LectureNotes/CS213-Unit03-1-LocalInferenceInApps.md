---
title: Integrating Local Inference into an App
description: "How an app uses a local model through a local server: errors, streaming, structured output, and conversation history."
keywords: Local inference, OpenAI SDK, streaming, structured output, JSON, LM Studio, Ollama, Jan
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Integrating Local Inference into an App</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Review from CS 212 and Week 1

- Calling a chat completion API, messages and roles, and multi-turn chats (see <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html" target="_blank">Chat Completion API</a> in the CS 212 notes)
- Asking for JSON and checking the answer, as in the CS 212 Dots and Boxes example, which also mentioned the `json_schema` response format
- Calling a local server with the OpenAI SDK (see [Intro to Using Local Models](CS213-Unit01-1-LocalModels.md#calling-a-local-model-from-a-program))

## Designing an App Around a Local Model

- Where the model runs: the user's computer, or a server on your network
- Which model: let the user choose, or ship with a default
- Configuration: server address and model name in a settings file, not in the code

## Local-Specific Problems

- The server isn't running, or the model isn't loaded
- A wrong model name may still get an answer from whichever model is loaded
- The first answer is slow while the model loads; keeping the model loaded
- Timeouts, retries, and telling the user what's wrong in plain words

## Constrained Output: Beyond Asking for JSON

- In CS 212 the schema was a suggested improvement. This week you use it, and see how it works
- How a server enforces a schema: grammar-constrained decoding, which only lets the model pick tokens that fit
- Defining the schema with Pydantic models, and validating the result
- Which local servers support it, and what happens when a small model fills a schema with nonsense

## Streaming and Concurrency

- Why streaming makes a slow model feel faster; `stream=True` and reading chunks
- Async requests, and why a local server may handle only one or a few at a time
- Measuring latency, time to first token, and tokens per second in your app

## Managing Context

- Review: the message list grows with every turn
- New: trimming or summarizing old turns, and the context length setting on a local server
- Memory cost of a long context on a small computer

## References

- <a href="https://lmstudio.ai/docs/developer/openai-compat/structured-output" target="_blank">Structured output</a>&mdash;LM Studio
- <a href="https://developers.openai.com/api/docs/guides/structured-outputs" target="_blank">Structured model outputs</a>&mdash;OpenAI
- <a href="https://developers.openai.com/api/docs/guides/streaming-responses" target="_blank">Streaming API responses</a>&mdash;OpenAI
- <a href="https://lmstudio.ai/docs/developer" target="_blank">LM Studio developer documentation</a>
- <a href="https://docs.ollama.com/" target="_blank">Ollama documentation</a>
- <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html" target="_blank">Chat Completion API</a>&mdash;CS 212 lecture notes


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
