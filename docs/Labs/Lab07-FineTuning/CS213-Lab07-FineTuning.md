---
title: "Lab 7: Fine-Tuning a Model"
description: Fine-tune a small open model with LoRA on the class's NVIDIA DGX Spark workstations, and compare it with the base model in LM Studio.
keywords: Fine-tuning, LoRA, Unsloth, PEFT, TRL, GGUF, LM Studio
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 7: Fine-Tuning a Model</h1>

<h2>Lab Instructions</h2>

- [Objectives](#objectives)
- [Before You Start](#before-you-start)
- [Part 1: Prepare the Dataset](#part-1-prepare-the-dataset)
- [Part 2: Fine-Tune on the Workstation](#part-2-fine-tune-on-the-workstation)
- [Part 3: Merge and Convert](#part-3-merge-and-convert)
- [Part 4: Compare](#part-4-compare)
- [Write Your Report](#write-your-report)
- [Submitting Your Lab Work on Canvas](#submitting-your-lab-work-on-canvas)
- [Grading Criteria](#grading-criteria)
- [Troubleshooting](#troubleshooting)
- [Reference](#reference)

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Prepare a small training dataset in chat format.
- Fine-tune a small model with LoRA.
- Merge the adapter and convert the model to GGUF.
- Compare the fine-tuned model with the base model.

## Before You Start

- Read the lecture notes, [Introduction to Fine-Tuning](../../LectureNotes/CS213-Unit08-1-FineTuning.md) and [The Fine-Tuning Workflow](../../LectureNotes/CS213-Unit08-2-FineTuningWorkflow.md).
- Get your account on the class's NVIDIA DGX Spark workstations, and connect with SSH. <!-- TODO: how students get access -->
- Plan for about 10 hours of compute time. Training runs wait in a queue, so start early.
- If you can't use the workstations, use NVIDIA DGX Cloud. <!-- TODO: how students get DGX Cloud access -->
- Use a model with 1 to 4 billion parameters that llama.cpp can convert. <!-- TODO: name the tested base model -->

## Part 1: Prepare the Dataset

- Choose a task or style to teach the model <!-- TODO: give a task, or a list of ideas -->
- Write or collect examples in chat format
- Split them into training and test sets

## Part 2: Fine-Tune on the Workstation

- Write and debug your training script in the interactive sandbox, with a few examples and a few steps
- Submit the full training run to the job queue
- Train LoRA adapters with Unsloth, or Hugging Face PEFT and TRL
- Watch the training and validation loss

## Part 3: Merge and Convert

- Merge the adapter into the base model
- Convert it to GGUF with llama.cpp
- Check the chat template, so the model doesn't ramble or never stop

## Part 4: Compare

- Download the GGUF file to your computer, and load it in LM Studio
- Ask the base model and your model the questions in your test set
- Call your model from the Lab 1 program by changing the model name

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **My Task and Data**: what you taught the model, and how many examples
1. **Training**: settings and loss
1. **Results**: base vs. fine-tuned answers on the test set
1. **Data and Ethics**: where your data came from, and whether you have the right to use it

## Submitting Your Lab Work on Canvas

This lab follows the weekly cycle in the syllabus:

- **Beta version:** share it with your lab partner on Discord by Saturday, 2/27.
- **Code review:** review your lab partner's beta version and submit the review by Tuesday, 3/2. See the <a href="https://lcc-cit.github.io/CS212-CourseMaterials/Labs/CodeReviewProcedure.html" target="_blank">code review procedure</a>.
- **Production version:** submit it by Thursday, 3/4.

Submit a link to your GitHub repository, or a zip file of your project folder without the `.venv` folder. Files to include:

- Your dataset and training script or notebook
- Your comparison results
- `README.md` with your report
- `pyproject.toml` and `uv.lock`, made by `uv`

Don't include the model files.

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| Dataset in the right format, with a test set | 8 |
| Fine-tuning runs, with loss reported | 10 |
| Model converted to GGUF and runs locally | 8 |
| Comparison and report | 14 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| Out of memory in the sandbox | The sandbox has about 12 GB. Test with a smaller model or fewer examples, and run the full job in the queue. |
| Out of GPU memory in the queue | Use a smaller model, a smaller batch size, or 4-bit loading (QLoRA). |
| Your job is still waiting in the queue | Other students are training too. Submit early, and test in the sandbox first so the job doesn't fail. |
| The model rambles or never stops | The chat template is probably wrong. Check it when you convert. |
| The fine-tuned model is worse at everything | You may have trained too long. Use fewer epochs or a lower learning rate. |

## Reference

- <a href="https://unsloth.ai/docs" target="_blank">Unsloth documentation</a>
- <a href="https://huggingface.co/docs/peft/index" target="_blank">PEFT documentation</a>&mdash;Hugging Face
- <a href="https://github.com/ggml-org/llama.cpp" target="_blank">llama.cpp</a>&mdash;GitHub repository


*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
