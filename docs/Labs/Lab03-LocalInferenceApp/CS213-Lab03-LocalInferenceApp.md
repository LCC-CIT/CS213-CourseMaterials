---
title: "Lab 3: Building an App with a Local Model"
description: Build a Python app that uses a local model through LM Studio's server, with streaming, structured output, and error handling.
keywords: Local inference, LM Studio, OpenAI SDK, streaming, structured output
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 3: Building an App with a Local Model</h1>

<h2>Lab Instructions</h2>

- [Objectives](#objectives)
- [Before You Start](#before-you-start)
- [Part 1: Plan Your App](#part-1-plan-your-app)
- [Part 2: Connect to the Local Server](#part-2-connect-to-the-local-server)
- [Part 3: Stream and Structure](#part-3-stream-and-structure)
- [Part 4: Measure](#part-4-measure)
- [Write Your Report](#write-your-report)
- [Submitting Your Lab Work on Canvas](#submitting-your-lab-work-on-canvas)
- [Grading Criteria](#grading-criteria)
- [Troubleshooting](#troubleshooting)
- [Reference](#reference)

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Write an app that uses a local model to do a useful job.
- Handle a server that isn't running, a model that isn't loaded, and slow answers.
- Stream answers, and get structured output that your program can use.
- Measure how your app performs on your computer.

## Before You Start

- Read the lecture notes, [Integrating Local Inference into an App](../../LectureNotes/CS213-Unit03-1-LocalInferenceInApps.md) and [Running a Model Inside Your App](../../LectureNotes/CS213-Unit03-2-RunningModelsInYourApp.md).
- Finish [Lab 1](../Lab01-LocalLLM/CS213-Lab01-LocalModels.md), so LM Studio and a model are on your computer.

## Part 1: Plan Your App

- App idea <!-- TODO: give a required app, or a list of ideas, such as a note summarizer or a message sorter -->
- Choose a model that fits your computer, using what you learned in Lab 1
- Put the server address and model name in a settings file

## Part 2: Connect to the Local Server

- Check that the server is running and the model is available before the first request
- Check the model's name yourself: LM Studio may answer with whichever model is loaded, even if the name is wrong
- Show a clear message when something is wrong
- Optional: start the server and load the model with LM Studio's `lms` command

## Part 3: Stream and Structure

- Stream the model's answers to the screen
- Get JSON output for at least one feature, and check it before you use it

## Part 4: Measure

- Time the first answer and later answers
- Try a second model, and compare speed and quality

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **My App**: what it does, and the model you chose
1. **Handling Problems**: what happens when the server is off or the model is missing
1. **Measurements**: speed of the first and later answers, for both models
1. **Local or Cloud?**: would your app be better with a cloud model, and why

## Submitting Your Lab Work on Canvas

This lab follows the weekly cycle in the syllabus:

- **Beta version:** share it with your lab partner on Discord by Saturday, 1/23.
- **Code review:** review your lab partner's beta version and submit the review by Tuesday, 1/26. See the <a href="https://lcc-cit.github.io/CS212-CourseMaterials/Labs/CodeReviewProcedure.html" target="_blank">code review procedure</a>.
- **Production version:** submit it by Thursday, 1/28.

Submit a link to your GitHub repository, or a zip file of your project folder without the `.venv` folder. Files to include:

- Your app's code and settings file
- A screenshot of your app running
- `README.md` with your report
- `pyproject.toml` and `uv.lock`, made by `uv`

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| App does a useful job with a local model | 10 |
| Error handling for the server and model | 8 |
| Streaming | 5 |
| Structured output that's checked | 7 |
| Report with measurements | 10 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| Connection error | Start LM Studio's server, as in Lab 1. |
| A different model answers than the one you asked for | Check the name with `client.models.list()`, and load the right model. |
| The JSON is broken | Use the server's response format option, or ask the model again. |

## Reference

- <a href="https://lmstudio.ai/docs/developer" target="_blank">LM Studio developer documentation</a>
- <a href="https://lmstudio.ai/docs/developer/openai-compat/structured-output" target="_blank">Structured output</a>&mdash;LM Studio
- <a href="https://github.com/openai/openai-python" target="_blank">OpenAI Python SDK</a>


*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
