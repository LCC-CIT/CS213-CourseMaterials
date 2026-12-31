---
title: Model Routers
description: Why apps use more than one model and how a model router chooses which model gets each request.
keywords: Model router, LLM routing, cost, latency, LiteLLM, OpenRouter, RouteLLM
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Model Routers</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Why Use More Than One Model?

- Cost, speed, quality, privacy, and availability
- Example: most requests are easy, a few are hard

## What a Router Does

- Look at a request, choose a model, send it, return the answer
- Routing vs. fallback vs. load balancing

## Ways to Decide

- Rules: keywords, length, or the kind of task
- A classifier trained to predict which model will do well
- A small LLM that decides
- Cascades: try a small model first, and move up if the answer isn't good enough

## Routers You Can Use

- LiteLLM: one API for many providers, with routing and fallbacks
- OpenRouter: the aggregator you used in CS 212, now as a router, with its Auto Router choosing the model
- RouteLLM: an open-source framework for learned routers
- Routers built into products, such as the model picker in chat apps

## Measuring a Router

- Quality, cost, and speed, compared with always using one model
- Building a small test set

## References

- <a href="https://docs.litellm.ai/docs/routing" target="_blank">Router</a>&mdash;LiteLLM documentation
- <a href="https://openrouter.ai/docs/quickstart" target="_blank">OpenRouter quickstart</a>
- <a href="https://github.com/lm-sys/RouteLLM" target="_blank">RouteLLM</a>&mdash;GitHub repository


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
