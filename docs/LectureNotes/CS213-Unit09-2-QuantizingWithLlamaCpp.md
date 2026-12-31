---
title: Quantizing a Model with llama.cpp
description: How to convert a Hugging Face model to GGUF, quantize it with llama.cpp, and compare the results.
keywords: llama.cpp, GGUF, llama-quantize, convert_hf_to_gguf, perplexity, benchmark
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Quantizing a Model with llama.cpp</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Getting llama.cpp

- Prebuilt releases vs. building from source
- llama.cpp on the class's DGX Spark workstations (ARM64 Linux with an NVIDIA GPU) <!-- TODO: confirm it's installed -->
- The Python conversion scripts

## Step 1: Convert to GGUF

- Downloading a model from Hugging Face
- `convert_hf_to_gguf.py` to make an F16 GGUF file

## Step 2: Quantize

- `llama-quantize` with different types
- Making an importance matrix with `llama-imatrix`

## Step 3: Compare

- File size
- Speed with `llama-bench`
- Quality with `llama-perplexity` and your own questions
- A table of results

## Using Your Quantized Model

- Loading it in LM Studio or Jan
- Sharing it: model cards and licenses

## Demo

- Live demo: quantizing the model from the week 8 demo

## References

- <a href="https://github.com/ggml-org/llama.cpp" target="_blank">llama.cpp</a>&mdash;GitHub repository
- <a href="https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md" target="_blank">llama.cpp quantize tool</a>&mdash;GitHub


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
