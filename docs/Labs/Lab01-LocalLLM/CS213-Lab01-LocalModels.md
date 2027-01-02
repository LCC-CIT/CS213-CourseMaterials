---
title: "Lab: Running an LLM on a Local Machine with LM Studio"
description: Instructions for running a local LLM with llama.cpp and LM Studio and calling it from a Python program
keywords: LM Studio, llama.cpp, local LLM, chat completion API
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Running an LLM on a Local Machine</h1>

<h2>Lab Instructions: LM Studio Version</h2>

[TOC]

## Objectives

By the end of this lab you will be able to:

- Install an LLM inference program on a computer and use it to run an LLM.
- Choose a model that fits your computer's resources.
- Use a Python program to call the local model through its *chat completion API*.
- Explain when a local model is a good choice and when a cloud model is better.

## Before You Start

Read the lecture notes, [Intro to Using Local Models](../../LectureNotes/CS213-Unit01-1-LocalModels.md). They explain the terms and ideas you will use in this lab.

This unit also has an example, [Model Fit](../../Examples/Unit01-ModelFit/README.md). It predicts how fast a model can run and then measures it.

This lab uses [LM Studio](https://lmstudio.ai), a free app that downloads and runs LLMs on your own computer.

You need:

- One of these computers:
  - Windows 10 or newer, or Linux (Ubuntu 20.04 or newer is recommended). One of these processors is required:
    - An x64 processor that supports AVX2&mdash;most Intel processors made since 2013 and AMD processors made since 2015 do.
    - An ARM64 processor.
  - A Mac with Apple Silicon (M1 or newer) and macOS 14 or newer. LM Studio doesn't run on Intel Macs.
- At least 8 GB of memory (RAM). (16 GB is better.) You don't need a GPU.
- About 15 GB of free disk space.
- Time to download 6 to 8 GB. This can take an hour or more on a slow connection, so you may want to do it on campus.
- `uv`, which you used in CS 212. See <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit02-5-PythonProjects.html" target="_blank">Python Projects</a> in the CS 212 lecture notes.

## Part 1: Install LM Studio and Two Models

### Install LM Studio

1. Download LM Studio from [lmstudio.ai/download](https://lmstudio.ai/download), install it, and start it. Be sure to choose **LM Studio**, not *LM Studio Bionic*, which is a different app at the top of the same page.

2. If you already have LM Studio, check its version number and update it. This lab was written for version 0.4.32. Older versions may not be able to download or run these models, and their menus are different.

   LM Studio closes while it updates, and Windows may ask for an administrator's permission. If you can't update it, contact your instructor before you go on.

3. If LM Studio offers you a model the first time it starts, you can skip it. You will choose your own models. If your computer has an NVIDIA graphics card, LM Studio may also download an engine for it (about 700 MB). Let it finish.

4. Download a small model that will run on almost any computer:
   - Click *Model Search* in the left sidebar. If an announcement covers the search box, close it.
   - Search for `gemma 3 1b`. If you see "No results found", wait a few seconds for the search to finish.
   - Click **Gemma 3 1B** in the list. It may not be the first one, so don't confuse it with *Gemma 4 31B*, which is a much bigger model. The name at the top of the model's page should be `google/gemma-3-1b`.
   - Click *Download*. The download is less than 1 GB.

5. Start a new chat. Press *Ctrl + L* (*Cmd + L* on a Mac) to open the list of your models, and select the model.

6. Send this message:

   ```
   Explain recursion to a new programmer in about 100 words.
   ```

   The first answer can take a minute. LM Studio shows the model's speed (*tok/sec*, which means tokens per second) with each answer. Write it down.

### Add a Second Model

1. Find out how much memory (RAM) your computer has. In LM Studio, go to *Settings > Hardware* and look at *Memory Capacity*. If you have a separate graphics card, its memory (VRAM) is listed too. If your computer only has integrated graphics, such as Intel UHD Graphics, ignore the VRAM number. That memory is part of your RAM.

2. Choose a model from this table, or use what you learned in [Choosing a Model](../../LectureNotes/CS213-Unit01-1-LocalModels.md#choosing-a-model) to pick a different one.

   | **Your RAM** | **Model** | **Search for this in LM Studio** | **Download size** |
   | --- | --- | --- | --- |
   | 8 GB or more | Gemma 4 E2B | `gemma 4 e2b` | About 4.4 GB |
   | 16 GB or more | Gemma 4 E4B | `gemma 4 e4b` | 6 to 7 GB |

3. Download the model:
   - Search for it in *Model Search*, and click its name in the list. If you chose one from the table, the name at the top of its page should be `google/gemma-4-e2b` or `google/gemma-4-e4b`.
   - Open the list under *Download Options* to see the different quantizations. An icon next to each one shows whether it fits your computer. After you choose one, look for a message below the list, such as *Full GPU Offload Possible*. If it says *Likely too large*, choose a smaller one.
   - Choose a 4-bit version, such as `Q4_K_M`, and write down its name. On a Mac it may just say *4bit*.
   - Click *Download*.

4. Start a new chat and select your second model. Send it the same message you sent the first model. Write down the tokens per second.

   If the model is too slow, turn off reasoning by clicking the *Think* button below the message box.

   If the model won't download or load, look at [Troubleshooting](#troubleshooting) and try a smaller one. If you still can't get a second model to run, save the error message for your report and go on with your first model. You won't lose points for this.

5. Compare the speed and the quality of the two answers, and decide which model you will use for the rest of this lab. If the second model is too slow to use, choose the first one.

## Part 2: Chat with Your Model

1. Close programs you aren't using, so the model has more memory.

2. Start a new chat and select the model you decided to use. If your model has a *Think* button, turn it on or off and use the same setting for all three questions.

3. Ask the model three questions that you make up:
   - One about a **fact** that you can check.
   - One that needs **reasoning**, like a word problem or a logic puzzle.
   - One that asks it to **write** something short, like a short computer program.

   Write down the tokens per second for each answer.

4. Take a screenshot that shows at least one of your questions, its answer, and the token speed. Save it as `lmstudio_chat.png`.

5. Find out what hardware the model is using:
   - Windows or Linux: go to *Settings > Hardware* and look at the *GPUs* section. If a GPU is listed and turned on, LM Studio can use it. If the GPU is turned off, or no GPU is listed, the model runs on your CPU. You don't need to change this setting.
   - macOS: LM Studio uses the GPU that is built into your Mac's Apple Silicon chip.

6. Open the program that shows how busy your computer is:
   - Windows: *Task Manager*, on the *Performance* tab
   - macOS: *Activity Monitor*
   - Linux: *System Monitor*, or run `top`

   Then see how the model uses your computer:
   - In LM Studio, click the eject button (&#x23CF;) next to the model's name at the top of the window, so that no model is loaded. Write down the CPU and memory use, and the GPU use if it's shown.
   - Start a new chat, select your model, and ask it for something long, so you have time to watch. For example: `Write a 1,500-word story about a robot who learns to paint.`
   - While it's answering, write down the numbers again and take a screenshot of the system monitor. Save it as `system_monitor.png`.

7. Ask an online chatbot (Gemini, ChatGPT, Claude, etc.) the three questions from step 3, so you can compare the answers in your report.

## Part 3: Check the API

1. Start the server in LM Studio:
   - Click *Model Server* in the left sidebar. (Some versions call it *Developer*.)
   - Turn on the *Status* switch.
   - Check that the address is `http://127.0.0.1:1234` or `http://localhost:1234`. They mean the same thing.
   - Click *Server Settings* and check that *Require Authentication* is off. Leave the other settings as they are.

   Keep LM Studio running until you finish Part 3. If you quit LM Studio, the server stops.

2. Make a new project and add the OpenAI SDK:

   ```
   uv init --no-package local_llm
   cd local_llm
   uv add openai
   ```

   `uv` also makes a file named `main.py`. You won't need it, so you can delete it.

3. In that folder, make a file named `check_setup.py` and copy this program into it. Change `STUDENT_NAME` to your name. You will change `MODEL` in the next step.

   ```python
   """Check that LM Studio's server works, and save the results in evidence.json."""
   
   import json
   import platform
   import sys
   import time
   
   from openai import APIConnectionError, OpenAI
   
   STUDENT_NAME = "Your Name"
   MODEL = "your-model-name"
   
   SERVER = "http://127.0.0.1:1234/v1"
   
   # LM Studio doesn't need an API key, but the SDK requires one.
   client = OpenAI(base_url=SERVER, api_key="not-needed")
   
   # Get the names of the models that LM Studio can use.
   available_models = []
   try:
       for model in client.models.list():
           available_models.append(model.id)
   except APIConnectionError:
       sys.exit("Can't connect to " + SERVER + ". Did you start LM Studio's server?")
   
   print("Models:")
   for name in available_models:
       print("  ", name)
   if MODEL not in available_models:
       sys.exit("Change MODEL to one of the names in this list, and run the program again.")
   
   print("Asking", MODEL, "a question. The first answer can take a minute...")
   start = time.time()
   response = client.chat.completions.create(
       model=MODEL,
       messages=[
           {"role": "user", "content": f"Write a two-line poem for {STUDENT_NAME}."}
       ],
       # Turn off reasoning, so the answer comes sooner.
       reasoning_effort="none",
   )
   seconds = round(time.time() - start, 1)
   
   evidence = {
       "student": STUDENT_NAME,
       "computer": platform.platform(),
       "server": SERVER,
       "model": MODEL,
       "available_models": available_models,
       "seconds": seconds,
       "response": response.model_dump(),
   }
   
   with open("evidence.json", "w", encoding="utf-8") as file:
       json.dump(evidence, file, indent=2)
   
   print(response.choices[0].message.content)
   print("Model that answered:", response.model)
   print("Answered in", seconds, "seconds. Saved evidence.json.")
   ```

   The lecture notes explain how this code is different from [calling a cloud model](../../LectureNotes/CS213-Unit01-1-LocalModels.md#calling-a-local-model-from-a-program).

4. Run it:

   ```
   uv run check_setup.py
   ```

   The first time, the program prints the names of the models in LM Studio and stops. Find the model you decided to use, and copy its name into `MODEL` exactly as it's shown. It may be a little different from the name you searched for. If you see a name with `embedding` in it, don't use it, because it isn't a chat model.

5. Run the program again. This time you should see a short poem with your name, the name of the model that answered, and a new file named `evidence.json`. Open the file and look at what the API sent back. Don't edit it.

`evidence.json` holds your name, your operating system version, the server's address, the names of the models in LM Studio, how long the answer took, and the API's response.

## Part 4: Write Your Report

Put your report in the project's `README.md` file. Write it in your own words. One or two pages is plenty. Use these three headings:

1. **My Computer and Models**
   - Your computer's RAM, its processor, and its GPU if it has one.
   - The two models you tried and the quantization of the second one. Compare their speed and the quality of their answers. If a model wouldn't run, include the error message and tell what you tried.
   - The model you chose for the rest of the lab, and why it's a good fit for your computer's memory.
   - The tokens per second for each of your three questions, and whether reasoning was on or off.
   - Whether LM Studio could use a GPU or only the CPU, and what changed in your computer's system monitor. Give the numbers from before the model was loaded and while it was answering.
2. **Local Model vs. Online Chatbot**
   - Your three questions, and the name of the online chatbot you used.
   - For each question, which answer was better and why. Include any mistakes you found.
3. **When I Would Use a Local Model**
   - One situation where a local model is the better choice, and one where a cloud model is better. Give a reason for each, based on what you saw in this lab.

## Peer Review

This lab doesn't involve much code writing, so you will do a *peer review* instead of a code review. You and a lab partner will check each other's screenshots and reports. You don't need to evaluate the code.

1. Beta version: By Saturday, 1/9, finish the whole lab, and then share your work in your team's Discord channel. Everyone does the same lab, so <u>don't share your work until it's complete</u>. It can still have mistakes. Include the files listed in [Submitting Your Lab Work on Canvas](#submitting-your-lab-work-on-canvas). Check your screenshots for anything private, such as the titles of your other chats, before you share them.
2. Peer review: Download the [Lab 1 Peer Review Form](CS213_PeerReviewForm-Lab01.docx) and fill out the "Beta" column for your lab partner's work. By Tuesday, 1/12, share the form in your team's Discord channel and submit it to [Lab 1&mdash;Peer Review](https://canvas.lanecc.edu/courses/5632/assignments/187720) on Canvas.
3. Production version: Use the review you received to improve your work, and fill out the "Prod." column of that form. By Thursday, 1/14, submit your lab work and the form to [Lab 1&mdash;Production Version](https://canvas.lanecc.edu/courses/5632/assignments/187114) on Canvas.

See [Getting and Giving a Peer/Code Review](../../CS213_GettingStartedGuide.md#getting-and-giving-a-peercode-review) in the Getting Started Guide for more about reviews, including what to do if your lab partner doesn't post a beta version or a review.

## Submitting Your Lab Work on Canvas

Submit a zip file of your `local_llm` folder, or a link to your GitHub repository. Put your screenshots, and the peer review form you received from your lab partner, in the folder too. Use exactly these file names, because some of the grading is automated:

| **File** | **From** |
| --- | --- |
| `lmstudio_chat.png` and `system_monitor.png` | Part 2 |
| `check_setup.py` and `evidence.json` | Part 3 |
| `README.md` | Part 4 |
| `pyproject.toml` and `uv.lock` | Made by `uv` |
| `CS213_PeerReviewForm-Lab01.docx` | Your lab partner, with the "Prod." column filled out by you |

**Don't include the `.venv` folder.** It holds thousands of files. If you're making a zip file, delete `.venv` first. You can get it back by running `uv sync`.

Before you submit, check your screenshots for anything private, such as the titles of your other chats.

Your instructor may ask you to run `check_setup.py` and show your model working in LM Studio.

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| **Setup and Chat** | **24** |
| `evidence.json` shows LM Studio's server running, the model available, and a response from the API | 10 |
| Screenshot shows a chat in LM Studio with your own question, the model's answer, and the token speed | 8 |
| Screenshot shows your computer's system monitor, and your report compares the numbers from before the model was loaded and while it was answering | 6 |
| **Report** | **16** |
| Describes your computer, compares your two models, explains your choice, and gives the speeds you measured | 6 |
| Compares the local and online answers to your three questions | 6 |
| Gives a situation that suits a local model and one that suits a cloud model, with reasons based on what you saw in this lab | 4 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| Connection error, or "could not connect" | LM Studio's server isn't running. Start LM Studio, click *Model Server*, and turn on the *Status* switch. |
| The program says to change `MODEL` | Copy a name from the list that `check_setup.py` prints. It must match exactly, including capital letters. |
| An error message that mentions *reasoning* | Your model may not have a reasoning setting. Delete the `reasoning_effort="none",` line and run the program again. |
| A download says "Checksum failed" or never finishes | Your version of LM Studio is probably too old. Update it, and download the model again. |
| "Failed to load model" | Your version of LM Studio may be too old for the model, or the model may be too big for your computer's memory. Update LM Studio, or try a smaller model. |
| `check_setup.py` takes more than a few minutes | Some reasoning models ignore the setting that turns off reasoning. Press *Ctrl + C* to stop the program, change `MODEL` to one of the Gemma models, and run it again. |
| "No models loaded" | Load your model in LM Studio (*Ctrl + L*, or *Cmd + L* on a Mac), and run the program again. |
| Very slow answers | Close other programs and plug in your laptop. Ask for short answers. Turn off reasoning. If it's still too slow, use Gemma 3 1B. |
| Your computer freezes, or runs out of memory | Quit LM Studio to take the model out of memory. Then start it again and use a smaller model. |
| The first answer is slow, but the rest are faster | This is normal. The model has to be loaded into memory first. |

## Reference

- <a href="https://lmstudio.ai/docs/app" target="_blank">LM Studio documentation</a>
- <a href="https://lmstudio.ai/docs/developer/core/server" target="_blank">LM Studio's local API server</a>
- <a href="https://github.com/openai/openai-python" target="_blank">OpenAI Python SDK</a>



*Parts of this document were drafted using Claude Opus 5.6.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
