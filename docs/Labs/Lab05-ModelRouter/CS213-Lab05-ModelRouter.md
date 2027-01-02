---
title: "Lab 5: Building a Model Router"
description: Build a router that sends each prompt to a local model or a cloud model, with fallbacks and a log of which model answered.
keywords: Model router, LiteLLM, local model, cloud model, fallback
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 5: Building a Model Router</h1>

<h2>Lab Instructions</h2>

[TOC]

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Write routing rules that choose a local or a cloud model for each prompt.
- Use LiteLLM to call a local server and a cloud provider through one interface.
- Add fallbacks, and log which model answered each prompt.
- Compare the router with always using one model.

## Before You Start

- Read the lecture notes, [Model Routers](../../LectureNotes/CS213-Unit06-1-ModelRouters.md) and [Building a Router](../../LectureNotes/CS213-Unit06-2-BuildingARouter.md).
- Optional: look at the example for this unit, [Answer Cascade](../../Examples/Unit06-AnswerCascade/README.md). It moves up to a larger model when a small one isn't sure.
- Get an API key for a cloud provider, and keep it in a `.env` file. <!-- TODO: which provider, and any free credits -->
- Have LM Studio's server running with a small model.

## Part 1: Set Up LiteLLM

- Add LiteLLM to a new `uv` project
- Call the local model and the cloud model with the same code

## Part 2: Write the Routing Rules

- Decide which prompts go where, and write the rules down first
- Include a privacy rule: prompts marked private never go to the cloud
- Optional: use the small local model as a classifier that picks the route

## Part 3: Fallbacks and Logging

- If the chosen model fails or isn't running, try the other one (unless the privacy rule says no)
- Log the model, time, and tokens for every prompt

## Part 4: Test the Router

- Run a test set of prompts <!-- TODO: provide a test set, or have students write one -->
- Compare quality, speed, and estimated cost with using only the local model and only the cloud model

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **My Routing Rules**: what they are and why
1. **Results**: a table comparing the router with each single model
1. **Fallbacks**: what happened when you stopped the local server
1. **Reflection**: when a router is worth the extra complexity

## Submitting Your Lab Work on Canvas

This lab follows the weekly cycle in the syllabus:

- **Beta version:** by Saturday, 2/13, finish the whole lab, and then share a link to your GitHub repository in your team's Discord channel. Everyone does the same lab, so <u>don't share your work until it's complete</u>. It can still have bugs.
- **Code review:** fill out the "Beta" column of the [code review form](../CS213_CodeReviewForm.docx) for your lab partner's work, and submit it by Tuesday, 2/16. See [Getting and Giving a Peer/Code Review](../../CS213_GettingStartedGuide.md#getting-and-giving-a-peercode-review) in the Getting Started Guide.
- **Production version:** fill out the "Prod." column of the review you received, and put the form in your repository. Submit a link to the repository by Thursday, 2/18.

Submit a link to your GitHub repository, not a zip file. If the repository is private, add your instructor and lab partner as collaborators. Don't put the `.venv` folder in the repository. Files to include:

- Your router code
- Your test prompts and log file
- `README.md` with your report
- `pyproject.toml` and `uv.lock`, made by `uv`

Don't include your `.env` file.

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| Router sends prompts to the right model | 12 |
| Privacy rule and fallbacks | 8 |
| Log of which model answered | 5 |
| Comparison and report | 15 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| The cloud call says the API key is missing | Check the `.env` file and how your program loads it. |
| Every prompt goes to the same model | Print the router's decision and the reason for each prompt. |

## Reference

- <a href="https://docs.litellm.ai/docs/routing" target="_blank">Router</a>&mdash;LiteLLM documentation
- <a href="https://docs.litellm.ai/docs/proxy/auto_routing" target="_blank">Auto routing</a>&mdash;LiteLLM documentation
- <a href="https://openrouter.ai/docs/guides/routing/routers/auto-router" target="_blank">Auto Router</a>&mdash;OpenRouter


*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
