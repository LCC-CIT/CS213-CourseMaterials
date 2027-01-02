---
title: "Lab 3: Building an App with a Local Model"
description: Port an app to a local model, enforce structured output with a JSON schema, stream answers, handle several requests, and compare local models on your own test set.
keywords: Local inference, LM Studio, OpenAI SDK, streaming, structured output
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 3: Building an App with a Local Model</h1>

<h2>Lab Instructions</h2>

[TOC]

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Port an app that uses a cloud chat completion API to a local model.
- Enforce structured output with a JSON schema, not only a prompt.
- Stream answers, and send several requests at once.
- Compare two or three local models on a test set for your app.

## Before You Start

- Read the lecture notes, [Integrating Local Inference into an App](../../LectureNotes/CS213-Unit03-1-LocalInferenceInApps.md) and [Running a Model Inside Your App](../../LectureNotes/CS213-Unit03-2-RunningModelsInYourApp.md).
- Optional: look at the example for this unit, [Event Extractor](../../Examples/Unit03-EventExtractor/README.md). It turns announcements into calendar data with a local model.
- Finish [Lab 1](../Lab01-LocalLLM/CS213-Lab01-LocalModels.md), so LM Studio and a model are on your computer.
- Use the app you wrote in CS 212 Lab 7, which added a chat completion API call to your Lab 6 app, or the starter app, [Message Triage](../../Examples/Lab03-MessageTriage/README.md). It sorts help desk messages with a cloud model and comes with 20 test messages. To use it, open the <a href="https://github.com/LCC-CIT/CS213-Lab03-MessageTriage" target="_blank">CS213-Lab03-MessageTriage</a> template repository, click **Use this template**, and make a repository of your own from it.

## Part 1: Port the App

- Move the server address and model name into a settings file
- Point the app at LM Studio's server
- Check that the server is running and the model is loaded before the first request; LM Studio may answer with whichever model is loaded, even if the name is wrong
- Optional: start the server and load the model with LM Studio's `lms` command

## Part 2: Enforce Structured Output

- Define the app's response as a Pydantic model
- Send its JSON schema as the response format, so the server constrains the answer
- Validate every answer, and handle the ones that fail

## Part 3: Stream and Run Requests at Once

- Stream the model's answers to the user
- Send several requests at once with the async client, and measure how the server handles them

## Part 4: Compare Models

- Write 20 test inputs with the outputs you expect, or use `data/messages.csv` if you started from Message Triage
- Run them through two or three local models, and record accuracy, valid JSON rate, and speed
- Choose the model for your app

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **Porting**: what you had to change to move from a cloud API to a local model
1. **Structured Output**: how often answers were valid with only a prompt vs. with a schema
1. **Performance**: time to first token, tokens per second, and what happened with several requests at once
1. **Model Comparison**: your results table and your choice

## Submitting Your Lab Work on Canvas

This lab follows the weekly cycle in the syllabus:

- **Beta version:** by Saturday, 1/23, finish the whole lab, and then share a link to your GitHub repository in your team's Discord channel. Everyone does the same lab, so <u>don't share your work until it's complete</u>. It can still have bugs.
- **Code review:** fill out the "Beta" column of the [code review form](../CS213_CodeReviewForm.docx) for your lab partner's work, and submit it by Tuesday, 1/26. See [Getting and Giving a Peer/Code Review](../../CS213_GettingStartedGuide.md#getting-and-giving-a-peercode-review) in the Getting Started Guide.
- **Production version:** fill out the "Prod." column of the review you received, and put the form in your repository. Submit a link to the repository by Thursday, 1/28.

Submit a link to your GitHub repository, not a zip file. If the repository is private, add your instructor and lab partner as collaborators. Don't put the `.venv` folder in the repository. Files to include:

- Your app's code and settings file
- Your test inputs and results
- A screenshot of your app running
- `README.md` with your report
- `pyproject.toml` and `uv.lock`, made by `uv`

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| App ported to a local model, with error handling | 8 |
| Schema-constrained output, validated | 10 |
| Streaming and concurrent requests | 6 |
| Model comparison on a test set | 8 |
| Report | 8 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| Connection error | Start LM Studio's server, as in Lab 1. |
| A different model answers than the one you asked for | Check the name with `client.models.list()`, and load the right model. |
| The server ignores the response format | Check that your server version supports JSON schema output, and that the schema is valid. |
| Requests at once are slower than one at a time | Local servers may run requests one after another. Check the server's parallel setting. |

## Reference

- <a href="https://lmstudio.ai/docs/developer" target="_blank">LM Studio developer documentation</a>
- <a href="https://lmstudio.ai/docs/developer/openai-compat/structured-output" target="_blank">Structured output</a>&mdash;LM Studio
- <a href="https://github.com/openai/openai-python" target="_blank">OpenAI Python SDK</a>


*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
