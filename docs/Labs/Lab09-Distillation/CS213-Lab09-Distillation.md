---
title: "Lab 9: Distilling a Model (Optional)"
description: "Optional lab: use a large teacher model to make training data, fine-tune a small student model on it, and compare the two."
keywords: Distillation, teacher model, student model, synthetic data, fine-tuning, DGX Spark
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 9: Distilling a Model (Optional)</h1>

<h2>Lab Instructions</h2>

[TOC]

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Use a large open teacher model to generate training data for one task.
- Filter the teacher's answers for quality.
- Fine-tune a small student model on the teacher's answers.
- Compare the student with the teacher and with the original small model.

## Before You Start

- Read the lecture notes, [Model Distillation](../../LectureNotes/CS213-Unit10-3-Distillation.md).
- Optional: look at the example for this unit, [Needs Reply](../../Examples/Unit10-NeedsReply/README.md). It distills a local LLM into a tiny decision model.
- Finish [Lab 7](../Lab07-FineTuning/CS213-Lab07-FineTuning.md). This lab reuses its fine-tuning workflow.
- Use the class's NVIDIA DGX Spark workstations. The teacher model needs the job queue. A free Kaggle notebook can work with a smaller teacher.
- Choose an open teacher model whose license allows training other models on its output. <!-- TODO: name a tested teacher and student -->

## Part 1: Choose a Task

- Pick one narrow task, such as classifying messages or answering questions in one subject
- Write 100 or more prompts for the task, and keep 20 for testing

## Part 2: Generate the Teacher's Answers

- Run the teacher model in the job queue and save its answers in chat format
- Remove answers that are wrong, too long, or off topic

## Part 3: Train the Student

- Fine-tune the student with LoRA, as in Lab 7
- Convert it to GGUF, and optionally quantize it, as in Lab 8

## Part 4: Compare

- Ask the teacher, the original student, and the distilled student your test prompts
- Compare quality, speed, and size

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **Task and Models**: the task, the teacher, and the student
1. **Data**: how many answers you generated and how many you kept
1. **Results**: a comparison table of the three models
1. **Licenses and Ethics**: whether the teacher's license allows this, and what the student copied from the teacher

## Submitting Your Lab Work on Canvas

This lab is optional. <!-- TODO: decide whether it's extra credit, and how many points --> Submit it by Tuesday, 3/16, the last day for late work. There is no code review for this lab.

Submit a link to your GitHub repository, not a zip file. If the repository is private, add your instructor as a collaborator. Don't put the `.venv` folder in the repository. Files to include:

- Your prompts, the filtered dataset, and your scripts
- Your comparison results
- `README.md` with your report
- `pyproject.toml` and `uv.lock`, made by `uv`

Don't include the model files.

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| Teacher answers generated and filtered | 10 |
| Student fine-tuned and runs locally | 10 |
| Comparison of the three models | 10 |
| Report | 10 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| The teacher model won't load | Use the job queue, which has more memory, or a smaller teacher. |
| The student learned the teacher's style but not its answers | Use more examples, or filter out the weak ones. |

## Reference

- <a href="https://huggingface.co/docs/trl/gkd_trainer" target="_blank">Generalized Knowledge Distillation Trainer</a>&mdash;Hugging Face TRL
- <a href="https://unsloth.ai/docs" target="_blank">Unsloth documentation</a>


*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
