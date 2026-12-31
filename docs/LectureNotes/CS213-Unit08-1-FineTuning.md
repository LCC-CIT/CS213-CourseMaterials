---
title: Introduction to Fine-Tuning
description: What fine-tuning is, when it's the right choice, and how LoRA and QLoRA make it possible on modest hardware.
keywords: Fine-tuning, LoRA, QLoRA, PEFT, training data, base model, instruction tuning
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Introduction to Fine-Tuning</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## What Fine-Tuning Is

- Review: pretraining and instruction tuning (from the week 1 notes on model types)
- Training an existing model further on your own examples

## Prompting, RAG, or Fine-Tuning?

- Prompting: try first, it's cheapest
- RAG: when the model needs facts from your documents
- Fine-tuning: when you need a consistent style, format, or task, or a smaller model that does one job well
- Decision table <!-- TODO -->

## How Much Hardware?

- Full fine-tuning: updates every weight, needs a lot of GPU memory
- LoRA: trains small adapter matrices instead
- QLoRA: LoRA on a 4-bit quantized model
- Where we'll train: the class's two NVIDIA DGX Spark workstations (128 GB of memory each), or free Kaggle notebooks

## Training Data

- Chat-format examples: messages with the answers you want
- How many examples, and quality over quantity
- Training, validation, and test sets

## Social and Ethical Issues

- Who owns the training data, and do you have the right to use it?
- Fine-tuning can remove safety training
- Bias in your examples becomes bias in the model
- Environmental impact: training on local workstations instead of cloud data centers

## Related: Distillation

- Training a small model to copy a large model's answers, to get a small model for one job
- How it compares with fine-tuning on examples you write
- Covered in the optional week 10 lecture, [Model Distillation](CS213-Unit10-3-Distillation.md)

## References

- <a href="https://arxiv.org/abs/2106.09685" target="_blank">LoRA: Low-Rank Adaptation of Large Language Models</a>&mdash;Hu et al., 2021
- <a href="https://arxiv.org/abs/2305.14314" target="_blank">QLoRA: Efficient Finetuning of Quantized LLMs</a>&mdash;Dettmers et al., 2023
- <a href="https://huggingface.co/docs/peft/index" target="_blank">PEFT documentation</a>&mdash;Hugging Face


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
