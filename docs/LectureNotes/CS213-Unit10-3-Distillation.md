---
title: Model Distillation
description: "Optional: how distillation trains a small student model from a large teacher model, and how to do it on the class workstations."
keywords: Distillation, knowledge distillation, teacher model, student model, synthetic data, small language model
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Model Distillation (Optional)</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## What Distillation Is

- A large *teacher* model trains a small *student* model
- Why: a small, fast model that runs locally and does one job almost as well as the big one
- Examples: small models released as distilled versions of larger ones, such as the DeepSeek-R1 distilled models

## Kinds of Distillation

- Response-based: the teacher writes answers, and the student is fine-tuned on them (synthetic training data)
- Logit-based: the student learns the teacher's probabilities for each token; needs the same tokenizer
- On-policy: the student writes answers and the teacher scores them (for example, TRL's GKD trainer)

## Distillation vs. Fine-Tuning vs. Quantization

- Fine-tuning (week 8): teach a model with examples you supply
- Distillation: the examples, or the targets, come from a bigger model
- Quantization (week 9): make the same model smaller with fewer bits
- Combining them: distill, then quantize, then run locally

## The Workflow

- 1. Choose the task, the teacher, and the student
- 2. Write the prompts, and have the teacher answer them
- 3. Filter the answers: remove wrong or low-quality ones
- 4. Fine-tune the student on the answers, using the week 8 workflow
- 5. Compare the student with the teacher and with the original student

## Compute

- Running a large open teacher model takes a lot of memory: the job queue on the DGX Spark workstations (about 120 GB)
- Generating the teacher's answers is often the slowest step
- Free alternative: a smaller teacher on Kaggle notebooks

## Social and Ethical Issues

- Many companies' terms of service don't allow using their models' output to train other models
- Check the teacher model's license
- The student copies the teacher's mistakes and biases

## References

- <a href="https://arxiv.org/abs/1503.02531" target="_blank">Distilling the Knowledge in a Neural Network</a>&mdash;Hinton, Vinyals, and Dean, 2015
- <a href="https://en.wikipedia.org/wiki/Knowledge_distillation" target="_blank">Knowledge distillation</a>&mdash;Wikipedia
- <a href="https://huggingface.co/docs/trl/gkd_trainer" target="_blank">Generalized Knowledge Distillation Trainer</a>&mdash;Hugging Face TRL
- <a href="https://arxiv.org/abs/2501.12948" target="_blank">DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning</a>&mdash;DeepSeek-AI, 2025


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
