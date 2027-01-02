---
title: "Lab 8: Quantizing a Model"
description: Quantize a model with llama.cpp on the class's NVIDIA DGX Spark workstations, and compare the size, speed, and quality of different versions.
keywords: Quantization, llama.cpp, GGUF, llama-quantize, perplexity, LM Studio
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 8: Quantizing a Model</h1>

<h2>Lab Instructions</h2>

[TOC]

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Convert a model to GGUF and quantize it at several levels.
- Measure file size, memory use, speed, and quality for each version.
- Choose the best version for your computer, and explain why.

## Before You Start

- Read the lecture notes, [How Quantization Works](../../LectureNotes/CS213-Unit09-1-Quantization.md) and [Quantizing a Model with llama.cpp](../../LectureNotes/CS213-Unit09-2-QuantizingWithLlamaCpp.md).
- Optional: look at the example for this unit, [Quantize by Hand](../../Examples/Unit09-QuantizeByHand/README.md). It shows what quantization does to the weights.
- Use your fine-tuned model from [Lab 7](../Lab07-FineTuning/CS213-Lab07-FineTuning.md), or a small base model. <!-- TODO: decide -->
- Use your account on the class's NVIDIA DGX Spark workstations, or a free Kaggle notebook. Plan for about 4 to 10 hours of compute time.

## Part 1: Quantize on the Workstation

- Work in the interactive sandbox for small models, and use the job queue for big ones
- Start from an F16 GGUF file
- Make Q8_0, Q4_K_M, and Q2_K versions with `llama-quantize`
- Optional: make an importance matrix and compare

## Part 2: Measure on the Workstation

- File size
- Speed with `llama-bench`
- Perplexity with `llama-perplexity`

## Part 3: Compare on Your Computer

- Download the versions and load each one in LM Studio
- Record memory use and tokens per second, as in Lab 1
- Ask each version the same questions, and compare the answers

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **Results Table**: size, speed, perplexity, and memory for each version
1. **Answer Quality**: where the answers got worse
1. **My Choice**: the version you'd use on your computer, and why

## Submitting Your Lab Work on Canvas

This lab follows the weekly cycle in the syllabus:

- **Beta version:** by Saturday, 3/6, finish the whole lab, and then share a link to your GitHub repository in your team's Discord channel. Everyone does the same lab, so <u>don't share your work until it's complete</u>. It can still have bugs.
- **Code review:** fill out the "Beta" column of the [code review form](../CS213_CodeReviewForm.docx) for your lab partner's work, and submit it by Tuesday, 3/9. See [Getting and Giving a Peer/Code Review](../../CS213_GettingStartedGuide.md#getting-and-giving-a-peercode-review) in the Getting Started Guide.
- **Production version:** fill out the "Prod." column of the review you received, and put the form in your repository. Submit a link to the repository by Thursday, 3/11.

Submit a link to your GitHub repository, not a zip file. If the repository is private, add your instructor and lab partner as collaborators. Don't put the `.venv` folder in the repository. Files to include:

- Your commands or script
- Your results table and test questions
- `README.md` with your report
- `pyproject.toml` and `uv.lock`, made by `uv`

Don't include the model files.

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| Three quantized versions made | 10 |
| Measurements on the workstation | 10 |
| Comparison on your computer | 10 |
| Report and choice | 10 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| `convert_hf_to_gguf.py` fails | Check that llama.cpp supports the model's architecture, and install the script's requirements. |
| The quantized model gives nonsense | Q2 versions of small models can be very poor. Compare with Q4 first. |

## Reference

- <a href="https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md" target="_blank">llama.cpp quantize tool</a>&mdash;GitHub
- <a href="https://huggingface.co/docs/hub/gguf" target="_blank">GGUF</a>&mdash;Hugging Face


*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
