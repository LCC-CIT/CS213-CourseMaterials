---
title: Current Topics in AI Programming
description: Recent developments in AI programming, including decision models and agent harnesses.
keywords: Current topics, agent harness, AI agents, decision models
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Current Topics in AI Programming</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## What's New This Term

- Recent model releases and what they mean for developers <!-- TODO: update just before class -->

## Decision Models

- What a decision model is: a model that makes a structured decision instead of writing text
- Example: Jev, from TypeSafe AI, described by its makers as a "System One" model
- How Jev works
  - You send the data and a list of typed questions
  - Question types: yes or no, a choice from a list, or a score on a scale
  - It answers in one pass, with calibrated probabilities, not generated tokens
  - It can't explain its answers or do multi-step reasoning
- Uses: classifying messages, labeling data, routing requests to the right LLM (compare with the routers in week 6), and checking an agent's next step
- Decision models vs. LLMs vs. classical classifiers from CS 212
- Calling Jev from code <!-- TODO: choose how students will call it, such as Vercel's AI Gateway -->

## Agent Harnesses

- What a harness is: the program around the model that runs the agent loop
- Parts of a harness: tools, memory, permissions, context management, sub-agents
- Examples: the coding agents from week 2, and agent SDKs
- Building a simple harness from the tool-calling loop in week 4

## Social and Ethical Issues

- Review: jobs, energy use, and the other issues from CS 212 week 10
- New: agents that act for people, and who is responsible when they make a mistake
- New: decision models making choices about people without explaining them

## References

- <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit10-1-AiIssues.html" target="_blank">Social and ethical issues of AI</a>&mdash;CS 212 lecture notes
- <a href="https://thenewstack.io/typesafe-jev-system-one/" target="_blank">TypeSafe launched Jev because sequential LLMs are "totally useless for computers"</a>&mdash;Adrian Bridgwater, The New Stack, 2026
- <a href="https://www.coursera.org/articles/what-is-jev" target="_blank">What is Jev?</a>&mdash;Coursera
- <a href="https://www.anthropic.com/engineering/building-effective-agents" target="_blank">Building effective agents</a>&mdash;Anthropic
- <a href="https://openai.github.io/openai-agents-python/" target="_blank">OpenAI Agents SDK</a>&mdash;OpenAI


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
