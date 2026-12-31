---
title: How Quantization Works
description: How quantization stores model weights with fewer bits, the common formats, and how to measure the loss in quality.
keywords: Quantization, GGUF, k-quants, GPTQ, AWQ, MLX, perplexity
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>How Quantization Works</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Review

- Bits per parameter and file size (see [Quantization](CS213-Unit01-1-LocalModels.md#quantization) in the week 1 notes)

## From 16 Bits to 4

- Number formats: FP32, FP16, BF16, INT8, INT4
- Scaling: storing a block of weights with a shared scale
- Why some weights matter more than others

## Quantization Formats

- GGUF and llama.cpp's k-quants (Q4_K_M, Q5_K_M, Q8_0, and others)
- Importance matrix (imatrix) quantization
- GPTQ and AWQ for GPU inference
- MLX quantization on Macs
- Quantization-aware training

## Measuring Quality

- Perplexity
- Your own test questions
- Speed and memory use

## Choosing a Quantization

- Fitting the model to the hardware you have
- Larger model with more quantization vs. smaller model with less

## References

- <a href="https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md" target="_blank">llama.cpp quantize tool</a>&mdash;GitHub
- <a href="https://huggingface.co/docs/hub/gguf" target="_blank">GGUF</a>&mdash;Hugging Face
- <a href="https://huggingface.co/docs/transformers/main/en/quantization/overview" target="_blank">Quantization overview</a>&mdash;Hugging Face Transformers


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
