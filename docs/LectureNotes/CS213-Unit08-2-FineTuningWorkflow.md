---
title: The Fine-Tuning Workflow
description: The steps for fine-tuning a small open model with LoRA, evaluating it, and exporting it to run locally.
keywords: Fine-tuning, Unsloth, Hugging Face, TRL, LoRA, evaluation, GGUF
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>The Fine-Tuning Workflow</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## The Steps

- 1. Pick a base or instruction-tuned model
- 2. Prepare the dataset
- 3. Train LoRA adapters
- 4. Evaluate against the original model
- 5. Merge and export the model

## Tools

- Hugging Face Transformers, PEFT, and TRL
- Unsloth: faster fine-tuning with less memory
- MLX LM for Macs with Apple Silicon

## Training Settings

- Learning rate, epochs, batch size, and LoRA rank
- Reading the training and validation loss
- Overfitting: when the model memorizes your examples

## Training on the Class Workstations

- The two NVIDIA DGX Spark workstations: Linux, shared by the class
- Interactive sandbox (about 12 GB of memory) for writing and debugging your script with a small model
- Job queue (about 120 GB) for the full training run, one job at a time
- Plan for about 10 hours of compute per lab, and queue your job early
- Connecting with SSH, and copying files to and from the workstation <!-- TODO: access details -->
- A free alternative: Kaggle notebooks (an NVIDIA P100 GPU, about 30 hours a week), or Colab's free tier (GPU time limited and not guaranteed)
- Why not DGX Cloud: it has no free tier or student pricing

## Evaluating the Result

- Compare answers from the original and fine-tuned models on the test set
- Check that it didn't get worse at other things

## Running Your Model Locally

- Exporting to GGUF and loading it in LM Studio or Jan
- Preview: quantizing it in week 9

## Demo

- Live demo: fine-tuning a small Gemma model in a notebook

## References

- <a href="https://unsloth.ai/docs" target="_blank">Unsloth documentation</a>
- <a href="https://huggingface.co/docs/trl/index" target="_blank">TRL documentation</a>&mdash;Hugging Face
- <a href="https://github.com/ml-explore/mlx-lm" target="_blank">MLX LM</a>&mdash;GitHub repository
- <a href="https://www.kaggle.com/docs/efficient-gpu-usage" target="_blank">Efficient GPU usage tips</a>&mdash;Kaggle
- <a href="https://research.google.com/colaboratory/faq.html" target="_blank">Colab FAQ</a>&mdash;Google


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
