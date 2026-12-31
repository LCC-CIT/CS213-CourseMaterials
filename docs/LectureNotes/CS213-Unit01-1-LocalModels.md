---
title: Local Models
description: "Overview of running local models: pros and cons, hardware required, types of models and how to choose a model."
keywords: Open weight, local model, llama.cpp, GPU, NPU, quantization
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Intro to Using Local Models</h1>



<h2>Contents</h2>

[TOC]

## Local Models vs. Cloud Models

In CS 212 you used *cloud models*: your prompt went over the internet to a company's servers, and the answer came back. A *local model* runs on a computer you control, such as your own laptop. Running a model to get answers from it is called *inference*, so this is also called *local inference*.

You can only run a model locally if you can download it. Models that can be downloaded are called *open-weight* models, because the company that made them has published the weights.[^1] Gemma (Google), Qwen (Alibaba), and Mistral are examples. The most capable models from OpenAI, Anthropic, and Google are *proprietary*, so you can only use them through the cloud. The CS 212 notes have a list of <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html#open-model-providers" target="_blank">open model providers</a>.

### Pros and Cons

|  | **Local model** | **Cloud model** |
| --- | --- | --- |
| **Privacy** | Prompts and answers stay on your computer | Prompts are sent to a company's servers, which may log them |
| **Cost** | No charge per request, but you supply the computer and electricity | Subscription, or a charge per token |
| **Internet** | Only needed to download the model | Always needed |
| **Limits** | No rate limits | Rate limits and usage caps |
| **Changes** | The model stays the same until you change it | The provider can change or retire a model |
| **Quality** | Small models make more mistakes, especially on facts and hard reasoning | The largest and most capable models |
| **Speed** | Depends on your computer | Usually fast, even with very large models |
| **Setup** | You install and update everything | An account and an API key |

Privacy has a catch: the *model* runs on your computer, but the app around it might still use the internet. For example, if a chat app has web search turned on, your search terms go to a search service.

### When to Use Each

- A **local model** is a good fit when the data is private (medical, legal, or student records), when there is no reliable internet connection, or when a program makes a large number of simple requests, like sorting messages into categories.
- A **cloud model** is a good fit when the task needs strong reasoning, broad factual knowledge, or very long documents, or when your users' computers aren't powerful enough to run a model.

An app can use both: a local model for routine or private work and a cloud model for the hard problems.

## Programs for Running Local Models

A downloaded model is just a large file of numbers. You need a program to run it. There are two layers:

- An *inference engine* loads the model into memory and does the math that generates tokens.
- An *app* or *server* gives you a way to use the engine: a chat window, a command line, or an API that other programs can call.

```mermaid
graph LR
    Chat["Chat window"] --> Engine
    Program["Your Python program"] -->|"HTTP request"| Server["Local API server"]
    Server --> Engine["Inference engine<br>(such as llama.cpp)"]
    Engine --> Model["Model file"]
    Engine --> HW["CPU or GPU"]
```

### Inference Engines

- <a href="https://github.com/ggml-org/llama.cpp" target="_blank">**llama.cpp**</a> is one of the most widely used engines. It is open source and runs on Windows, macOS, and Linux, with or without a GPU. It reads model files in the *GGUF* format. You can use it by itself from the command line, but many people use it through one of the apps below.
- <a href="https://github.com/ml-explore/mlx-lm" target="_blank">**MLX**</a> is Apple's open-source machine learning framework for Macs with Apple Silicon (M1 or newer). The MLX LM package uses it to run and fine-tune LLMs. Models must be in the MLX format.
- <a href="https://onnxruntime.ai/" target="_blank">**ONNX Runtime**</a> is Microsoft's open-source engine. It runs models in the *ONNX* format, and it is the engine inside Foundry Local.

### Apps and Servers

| **Program** | **What it is** | **Engine** | **License** |
| --- | --- | --- | --- |
| <a href="https://www.jan.ai/" target="_blank">Jan</a> | Desktop chat app with a model catalog and a local server | llama.cpp, or MLX on Macs | Open source |
| <a href="https://lmstudio.ai/" target="_blank">LM Studio</a> | Desktop chat app with a model catalog, a local server, and detailed model settings | llama.cpp, or MLX on Macs | Free, but not open source |
| <a href="https://ollama.com/" target="_blank">Ollama</a> | Runs in the background. Used mostly from the command line and by other programs | llama.cpp, or MLX on Macs | Open source |
| <a href="https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local" target="_blank">Foundry Local</a> | Microsoft's kit for building local models into an app that you give to other people | ONNX Runtime | Microsoft's license terms |

- You don't need to install llama.cpp separately to use Jan or LM Studio. They include it.
- All four can act as a server that accepts OpenAI-style chat completion requests, so a program written for one needs only small changes to work with another.
- Jan, LM Studio, and Foundry Local don't support Macs with Intel processors. Ollama does, but it uses only the CPU on those Macs, so it's slow.

## Hardware for Local Models

You do **not** need a powerful computer or a GPU to run a small model. It will just run more slowly. Two things matter most: how much memory you have, and how fast that memory is.

### Memory: What Fits

The whole model has to be loaded into memory before it can answer. That's why the first answer takes longer than the rest.

- *RAM* is the computer's main memory, which the CPU uses.
- *VRAM* is memory that is built into a separate graphics card. It is much faster than RAM, but there is usually less of it.
- *Unified memory* is shared by the CPU and GPU. Macs with Apple Silicon use it, so the GPU can use most of the computer's memory.

If a model is too big for VRAM, llama.cpp can put part of it on the GPU and leave the rest in RAM. This works, but it's slower than fitting the whole model on the GPU.

The model isn't the only thing in memory. The operating system, your other programs, and the conversation itself also need space. The longer the *context* (the prompt plus the conversation so far), the more memory it uses.

**Rule of thumb:** choose a model file that is no bigger than about half of your RAM.

### Speed: Tokens per Second

The speed of a model is measured in *tokens per second*. A token is about three quarters of a word, so 10 tokens per second is around 450 words per minute, which is faster than most people read.

To generate each token, the engine reads nearly all of the model's weights from memory. The speed of the memory usually matters more than the speed of the processor. You can estimate the fastest possible speed:

> tokens per second &asymp; memory speed &divide; model size

For example, if memory can move 100 GB per second and the model is 5 GB, the limit is about 20 tokens per second. A model that is half the size can run about twice as fast on the same computer.

### CPU, GPU, and NPU

| **Processor** | **What it does well** | **Local models** |
| --- | --- | --- |
| **CPU** | General-purpose work | Always works. Fine for small models, slow for larger ones |
| **GPU** | Thousands of calculations at the same time, with fast memory | The best choice, if the model fits in its memory |
| **NPU** (neural processing unit) | AI calculations using very little power | Found in many newer laptops, but not every program can use it |

A program has to be written to use an NPU. Foundry Local supports several kinds. Programs based on llama.cpp normally use the CPU or GPU, so your laptop's NPU may sit idle while the model runs.

## Types of Models

### Size

The size of a model is the number of *parameters* it has, in billions. A model with "8B" in its name has about 8 billion. Models that run well on a laptop are usually between 1B and 10B, while the largest cloud models are thought to have a trillion or more. In general, more parameters means better answers, more memory, and less speed.

Some names have more than one number, or a letter in front of the number:

- **E** means *effective*. Gemma 4 E2B holds about 5 billion parameters, but more than half of them are in lookup tables that need little calculation. It runs about as fast as a model with 2 billion. The file still contains all 5 billion, so it's a bigger download than the name suggests.
- **A** means *active*, and it is used for *mixture of experts* (MoE) models. Gemma 4 26B A4B has 26 billion parameters, but uses only about 4 billion of them for each token. This makes it fast for its size, but all 26 billion still have to fit in memory.

### Purpose

- **Base** models have only been pretrained to predict the next token. They are a starting point for fine-tuning, not for chatting.
- **Instruction-tuned** models have been trained further to follow instructions and chat. Look for `it`, `instruct`, or `chat` in the name. This is the kind you want for the labs.
- **Reasoning** models can "think" before they answer. This often helps with math, logic, and coding, but it takes longer, because the thinking is made of tokens too. Many models let you turn it on or off.
- **Multimodal** models accept images or audio as well as text.
- **Specialized** models are trained for one kind of task, such as writing code or making *embeddings* (which you will use when we get to RAG).

### Quantization

Each parameter is a number, and models are usually trained with 16 bits for each one. *Quantization* stores the numbers with fewer bits. It's similar to saving a photo as a JPEG: the file is much smaller, and a small amount of quality is lost.

This table shows one 8B model (Llama 3.1 8B) at different levels of quantization:

| **Name** | **Bits per parameter** | **File size** | **Quality** |
| --- | ---: | ---: | --- |
| F16 | 16 | 16.1 GB | Original |
| Q8_0 | 8.5 | 8.5 GB | Almost the same as the original |
| Q4_K_M | 4.9 | 4.9 GB | Slightly lower. A good balance for most laptops |
| Q2_K | 3.2 | 3.2 GB | Noticeably lower |

The number after the `Q` is roughly the number of bits. You can estimate the size of any model:

> size in GB &asymp; billions of parameters &times; bits per parameter &divide; 8

For the Q4_K_M version of an 8B model, that's 8 &times; 4.9 &divide; 8 = 4.9 GB.

A larger model with 4-bit quantization usually gives better answers than a smaller model with 16 bits that takes the same amount of memory. You will quantize a model yourself later in the term.

## Choosing a Model

1. **Find out how much memory you have.** The model file should be no bigger than about half of your RAM. If you have a graphics card, a model that fits in its VRAM will be much faster.
2. **Decide what you need it to do.** For most uses, pick an instruction-tuned model. If you need images, code, or reasoning, look for a model that supports it.
3. **Pick the largest model that fits, using 4-bit quantization.** Q4_K_M is a good default.
4. **Try it with your own questions.** Published test scores (*benchmarks*) can help you make a short list, but they don't tell you how well a model will do your task.
5. **If it's too slow, choose a smaller model.** A useful answer now can be better than a slightly better one in five minutes.

### Reading a Model's Name

Most open-weight models can be downloaded from <a href="https://huggingface.co/models" target="_blank">Hugging Face</a>, and apps like Jan and LM Studio have catalogs that make it easier to find them. The name tells you most of what you need to know. For example, `unsloth/gemma-4-E4B-it-GGUF`:

| **Part** | **Meaning** |
| --- | --- |
| `unsloth` | Who published this copy. Here it's Unsloth, a company that makes quantized versions of other companies' models |
| `gemma-4` | The model family and version |
| `E4B` | The size: effectively 4 billion parameters |
| `it` | Instruction-tuned |
| `GGUF` | The file format, for llama.cpp |

- Anyone can post a model, and many people post their own versions of popular ones. Use copies from the company that made the model or from a well-known publisher.
- Check the license if you plan to use a model in an app. Some licenses restrict commercial use. Gemma 4 uses the Apache 2.0 license, which allows it.

### Suggested Models

These models from Google's <a href="https://deepmind.google/models/gemma/" target="_blank">Gemma</a> family are good ones to start with. The download sizes are approximate and are for 4-bit versions of the Gemma 4 models.

| **Your RAM** | **Model** | **Download size** | **Can it reason?** |
| --- | --- | ---: | --- |
| 8 GB, if E2B is too slow | Gemma 3 1B | 1 GB | No |
| 8 GB or more | Gemma 4 E2B | 4 GB | Yes |
| 16 GB or more | Gemma 4 E4B | 6 GB | Yes |

## Calling a Local Model from a Program

Jan, LM Studio, and Ollama can run a *server* on your computer. The server accepts the same kind of requests as the cloud services you used in CS 212, so you can use the same OpenAI SDK. (See <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html" target="_blank">Chat Completion API</a> in the CS 212 notes.)

```python
from openai import OpenAI

# This is the address of LM Studio's server.
client = OpenAI(base_url="http://127.0.0.1:1234/v1", api_key="not-needed")

response = client.chat.completions.create(
    model="your-model-name",
    messages=[{"role": "user", "content": "Explain how AI works in a few words"}],
)
print(response.choices[0].message.content)
```

Only three things are different from calling a cloud model:

- **The address.** `127.0.0.1`, also called *localhost*, always means "this computer". A request to that address never goes out on the internet. The number after the colon is the *port*, which identifies the program that should get the request.

  | **Program** | **Usual address** |
  | --- | --- |
  | Jan | `http://127.0.0.1:1337/v1` |
  | LM Studio | `http://127.0.0.1:1234/v1` |
  | Ollama | `http://127.0.0.1:11434/v1` |

- **The API key.** These servers don't need one unless you set one up. The SDK requires a value, so you can use any text. Because it isn't a secret, you don't need a `.env` file.
- **The model name.** It has to match the name the server uses. You can get a list of names with `client.models.list()`.

The server has to be running before your program can use it. If you quit the app, the server stops.

### Turning Off Reasoning

The reasoning button in a chat app controls that app's own chat window. A program that calls the server has to make its own choice, by sending an extra argument to `client.chat.completions.create()`. The argument isn't the same for every server:

| **Server** | **Argument that turns off reasoning** |
| --- | --- |
| Jan | `extra_body={"chat_template_kwargs": {"enable_thinking": False}}` |
| LM Studio | `reasoning_effort="none"` |

Servers can ignore an argument they don't recognize without giving you an error. If you turn off reasoning and the answers are still slow, check whether the model is still thinking. This is a good reminder that "OpenAI-compatible" servers aren't identical.

## References

- <a href="https://github.com/ggml-org/llama.cpp" target="_blank">llama.cpp</a>&mdash;GitHub repository
  - <a href="https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md" target="_blank">Quantization sizes</a>. The source of the quantization table above.
- <a href="https://docs.jan.ai/" target="_blank">Jan documentation</a>
- <a href="https://lmstudio.ai/docs/app" target="_blank">LM Studio documentation</a>
- <a href="https://docs.ollama.com/" target="_blank">Ollama documentation</a>
- <a href="https://github.com/ml-explore/mlx-lm" target="_blank">MLX LM</a>&mdash;GitHub repository
- <a href="https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local" target="_blank">What is Foundry Local?</a>&mdash;Microsoft
- <a href="https://ai.google.dev/gemma/docs/core" target="_blank">Gemma 4 overview</a>&mdash;Google. Includes a table of memory requirements.
- <a href="https://www.ibm.com/think/topics/llm-inference" target="_blank">What is LLM inference?</a>&mdash;IBM



*Note: Parts of this document were drafted with assistance from Claude Opus 5.6*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

[^1]: *Open-weight* isn't quite the same as *open source*. You can download and run an open-weight model, but the company usually doesn't publish the training data or everything you would need to recreate the model.

