---
title: Building a Router
description: How to build a router that chooses between a local and a cloud model, with fallbacks and logging.
keywords: Model router, local model, cloud model, fallback, privacy, classifier
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Building a Router</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Design

- Choose the models: one local, one or more cloud
- Decide the routing rule, and write it down before you code it
- Privacy rule: private requests never leave the computer

## Code Walkthrough

- One function that takes the messages and returns an answer and the model used
- Rule-based routing in Python
- Using a small local model as the classifier

## Fallbacks

- What to do when the chosen model fails, times out, or isn't running
- Fallbacks that respect the privacy rule

## Logging and Cost

- Record which model answered and how long it took
- Estimating cost from token counts

## References

- <a href="https://docs.litellm.ai/docs/routing" target="_blank">Router</a>&mdash;LiteLLM documentation
- <a href="https://arxiv.org/abs/2406.18665" target="_blank">RouteLLM: Learning to Route LLMs with Preference Data</a>&mdash;Ong et al., 2024
- <a href="https://arxiv.org/abs/2305.05176" target="_blank">FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance</a>&mdash;Chen et al., 2023


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
