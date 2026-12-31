---
title: "Lab: Running an LLM on a Local Machine with Jan"
description: Instructions for running a local LLM with llama.cpp and Jan and calling it from a Python program
keywords: Jan, llama.cpp, local LLM, chat completion API
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Running an LLM on a Local Machine</h1>

<h2>Lab Instructions: Jan Version</h2>

- [Objectives](#objectives)
- [Before You Start](#before-you-start)
- [Part 1: Install Jan and Two Models](#part-1-install-jan-and-two-models)
- [Part 2: Chat with Your Model](#part-2-chat-with-your-model)
- [Part 3: Check the API](#part-3-check-the-api)
- [Part 4: Write Your Report](#part-4-write-your-report)
- [Submitting Your Lab Work on Canvas](#submitting-your-lab-work-on-canvas)
- [Grading Criteria](#grading-criteria)
- [Troubleshooting](#troubleshooting)
- [Reference](#reference)

## Objectives

By the end of this lab you will be able to:

- Install an LLM inference program on a computer and use it to run an LLM.
- Choose a model that fits your computer's resources.
- Use a Python program to call the local model through its *chat completion API*.
- Explain when a local model is a good choice and when a cloud model is better.

## Before You Start

Read the lecture notes, [Intro to Using Local Models](../../LectureNotes/CS213-Unit01-1-LocalModels.md). They explain the terms and ideas you will use in this lab.

This version of the lab uses [Jan](https://www.jan.ai). There is also an [LM Studio version](CS213-Unit01-1-LocalModels-LMStudio.md). Do the version your instructor assigns.

You need:

- One of these computers:
  - Windows 10 or newer, or Linux. One of these processors is required:
    - An x64 processor that supports AVX2&mdash;most Intel processors made since 2013 and AMD processors made since 2015 do.
    - An ARM64 processor (Windows only).
  - A Mac with Apple Silicon (M1 or newer) and macOS 14 or newer. Jan can't run local models on Intel Macs.
- At least 8 GB of memory (RAM). (16 GB is better.) You don't need a GPU.
- About 15 GB of free disk space.
- Time to download up to 9 GB. This can take an hour or more on a slow connection, so you may want to do it on campus.
- `uv`, which you used in CS 212. See <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit02-5-PythonProjects.html" target="_blank">Python Projects</a> in the CS 212 lecture notes.

## Part 1: Install Jan and Two Models

### Install Jan

1. Download Jan from [jan.ai/download](https://www.jan.ai/download), install it, and start it. On Linux, follow [Jan's Linux instructions](https://docs.jan.ai/desktop/install/linux).

2. The first time Jan starts, it sets itself up, which can take a few minutes. Follow the steps on the screen. While Jan is setting up the engine, don't click *Skip for now*. Wait until it says *Engine ready*, and then click *Continue*. When Jan asks to collect data about how you use it, you can choose *Deny*.

3. When Jan offers you a recommended model, accept it. The download is about 3 GB.

4. Go to *Settings > Appearance* and make sure *Show token speed* is on. Jan shows the model's speed below each answer, in tokens per second.

5. Start a new chat and select the model. Then use the icons below the message box to turn off two tools, so the answers come only from the model. An icon is gray when its tool is off.
   - **Web search**: the globe icon.
   - **Shell**: the terminal icon (`>_`). When this is on, the model can run commands on your computer.

   If you don't see one of these icons, that tool isn't available, so there's nothing to turn off.

6. Send this message:

   ```
   Explain recursion to a new programmer in about 100 words.
   ```

   The first answer can take a minute. When you get it, write down the tokens per second.

7. Windows or Linux only: if your computer has integrated graphics, such as Intel UHD Graphics, and no separate graphics card, the model may run faster without the GPU. Go to *Settings > Hardware*, turn off the GPU in the *GPUs* section, and send the same message in a new chat. Keep the setting that is faster.

### Add a Second Model

1. Find out how much memory (RAM) your computer has.
   - Windows: *Settings > System > About*
   - macOS: *Apple menu > About This Mac*
   - Linux: run `free -h`

2. Choose a model from this table, or use what you learned in [Choosing a Model](../../LectureNotes/CS213-Unit01-1-LocalModels.md#choosing-a-model) to pick a different one.

   | **Your RAM** | **Model** | **Search for this in Jan** | **Download size** |
   | --- | --- | --- | --- |
   | 8 GB, if E2B is too slow | Gemma 3 1B | `gemma-3-1b-it` | Less than 1 GB |
   | 8 GB or more | Gemma 4 E2B | `unsloth/gemma-4-E2B-it-GGUF` | About 4 GB |
   | 16 GB or more | Gemma 4 E4B | `unsloth/gemma-4-E4B-it-GGUF` | About 6 GB |

3. Download the model in Jan:
   - Click *Hub* in the left sidebar.
   - Copy the search text from the table and paste it into the search box. For Gemma 3 1B, choose *Gemma-3-1b-It-GGUF* by *Ggml-Org*. For the Gemma 4 models, choose the one by *Unsloth*.
   - Check the label that tells you whether the model fits your computer. If it says *Won't fit*, choose a smaller model.
   - Click *Show variants* to see the model's download choices. Download the one tagged *Recommended*, and write down its quantization (for example, `IQ4_XS` or `Q4_K_M`). The download may be bigger than the size Jan shows, because Jan also downloads a file for working with images.

4. Start a new chat, select your second model, and check that web search and Shell are off. Send it the same message you sent the first model. Write down the tokens per second.

   If the model is too slow, turn off reasoning: click the brain icon below the message box and choose *Off*.

   If the model won't download or load, look at [Troubleshooting](#troubleshooting) and try a smaller one. If you still can't get a second model to run, save the error message for your report and go on with your first model. You won't lose points for this.

5. Compare the speed and the quality of the two answers, and decide which model you will use for the rest of this lab.

## Part 2: Chat with Your Model

1. Close programs you aren't using, so the model has more memory.

2. Start a new chat, select the model you decided to use, and check that web search and Shell are off. If your model has a brain icon, choose *On* or *Off* for reasoning and use the same setting for all three questions.

3. Ask the model three questions that you make up:
   - One about a **fact** that you can check.
   - One that needs **reasoning**, like a word problem or a logic puzzle.
   - One that asks it to **write** something short, like a short computer program.

   Write down the tokens per second for each answer.

4. Take a screenshot that shows at least one of your questions, its answer, and the token speed. Save it as `jan_chat.png`.

5. Find out what hardware the model is using:
   - Windows or Linux: go to *Settings > Hardware* and look at the *GPUs* section. If a GPU is listed and turned on, Jan can use it. If the GPU is turned off, or no GPU is listed, the model runs on your CPU.
   - macOS: Jan uses the GPU that is built into your Mac's Apple Silicon chip.

6. See how the model uses your computer:
   - Go to *Settings* and click *Llama.cpp*, under *Model Providers*. Click every *Stop* button in the list of models, so that no model is loaded. Wait a few seconds for the memory to be freed. If a *Stop* button doesn't change to *Start*, look at [Troubleshooting](#troubleshooting).
   - Go to *Settings > Hardware* and click *System Monitor*. Before you chat, write down the CPU and memory use, and the GPU use if it's shown.
   - Start a new chat, select your model, and ask it for something long, so you have time to watch. For example: `Write a 1,500-word story about a robot who learns to paint.`
   - While it's answering, write down the numbers again and take a screenshot of the System Monitor window. Save it as `system_monitor.png`.

7. Ask an online chatbot (Gemini, ChatGPT, Claude, etc.) the three questions from step 3, so you can compare the answers in your report.

## Part 3: Check the API

1. Start the server in Jan:
   - Go to *Settings > Local API Server*.
   - For *Default Model Local API Server*, select the model you decided to use in Part 1.
   - Click *Configuration* and check that *API Key* is empty. Leave the other settings as they are.
   - Click *Start Server* and wait until the button says *Stop Server*. This can take a minute.

   Keep Jan running until you finish Part 3. If you quit Jan, the server stops.

2. Make a new project and add the OpenAI SDK:

   ```
   uv init --no-package local_llm
   cd local_llm
   uv add openai
   ```

   `uv` also makes a file named `main.py`. You won't need it, so you can delete it.

3. In that folder, make a file named `check_setup.py` and copy this program into it. Change `STUDENT_NAME` to your name. You will change `MODEL` in the next step.

   ```python
   """Check that Jan's server works, and save the results in evidence.json."""
   
   import json
   import platform
   import sys
   import time
   
   from openai import APIConnectionError, OpenAI
   
   STUDENT_NAME = "Your Name"
   # Keep the r before the quotation marks. Names on Windows can have a backslash.
   MODEL = r"your-model-name"
   
   SERVER = "http://127.0.0.1:1337/v1"
   
   # Jan doesn't need an API key, but the SDK requires one.
   client = OpenAI(base_url=SERVER, api_key="not-needed")
   
   # Get the names of the models that Jan can use.
   available_models = []
   try:
       for model in client.models.list():
           available_models.append(model.id)
   except APIConnectionError:
       sys.exit("Can't connect to " + SERVER + ". Did you start Jan's server?")
   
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
       extra_body={"chat_template_kwargs": {"enable_thinking": False}},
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

   The first time, the program prints the names of the models in Jan and stops. Find the model you decided to use, and copy its name between the quotation marks after `MODEL = r`, exactly as it's shown. It may be a little different from the name you searched for. Don't use `sentence-transformer-mini`, or a name with `embedding` in it, because those aren't chat models.

5. Run the program again. This time you should see a short poem with your name, the name of the model that answered, and a new file named `evidence.json`. Open the file and look at what the API sent back. Don't edit it.

`evidence.json` holds your name, your operating system version, the server's address, the names of the models in Jan, how long the answer took, and the API's response. The response includes the location of the model's file, which usually shows the user name you use on your computer.

## Part 4: Write Your Report

Put your report in the project's `README.md` file. Write it in your own words. One or two pages is plenty. Use these three headings:

1. **My Computer and Models**
   - Your computer's RAM, its processor, and its GPU if it has one.
   - The two models you tried and the quantization of the second one. Compare their speed and the quality of their answers. If a model wouldn't run, include the error message and tell what you tried.
   - The model you chose for the rest of the lab, and why it's a good fit for your computer's memory.
   - The tokens per second for each of your three questions, and whether reasoning was on or off.
   - Whether Jan could use a GPU or only the CPU, and what changed in the System Monitor. Give the numbers from before the model was loaded and while it was answering.
2. **Local Model vs. Online Chatbot**
   - Your three questions, and the name of the online chatbot you used.
   - For each question, which answer was better and why. Include any mistakes you found.
3. **When I Would Use a Local Model**
   - One situation where a local model is the better choice, and one where a cloud model is better. Give a reason for each, based on what you saw in this lab.

## Submitting Your Lab Work on Canvas

No code review is needed for this lab assignment.

Submit a zip file of your `local_llm` folder, or a link to your GitHub repository. Put your screenshots in the folder too. Use exactly these file names, because some of the grading is automated:

| **File** | **From** |
| --- | --- |
| `jan_chat.png` and `system_monitor.png` | Part 2 |
| `check_setup.py` and `evidence.json` | Part 3 |
| `README.md` | Part 4 |
| `pyproject.toml` and `uv.lock` | Made by `uv` |

**Don't include the `.venv` folder.** It holds thousands of files. If you're making a zip file, delete `.venv` first. You can get it back by running `uv sync`.

Before you submit, check your screenshots for anything private, such as the titles of your other chats.

Your instructor may ask you to run `check_setup.py` and show your model working in Jan.

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| **Setup and Chat** | **24** |
| `evidence.json` shows Jan's server running, the model available, and a response from the API | 10 |
| Screenshot shows a chat in Jan with your own question, the model's answer, and the token speed | 8 |
| Screenshot shows Jan's System Monitor, and your report compares the numbers from before the model was loaded and while it was answering | 6 |
| **Report** | **16** |
| Describes your computer, compares your two models, explains your choice, and gives the speeds you measured | 6 |
| Compares the local and online answers to your three questions | 6 |
| Gives a situation that suits a local model and one that suits a cloud model, with reasons based on what you saw in this lab | 4 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| Connection error, or "could not connect" | Jan's server isn't running. Start Jan, go to *Settings > Local API Server*, and click *Start Server*. |
| The program says to change `MODEL` | Copy a name from the list that `check_setup.py` prints. It must match exactly, including capital letters and slashes. |
| An error message says the model failed to load | The model may be too big for your computer's memory, or too new for your version of Jan. Update Jan, or try a smaller model. |
| The model runs commands, or searches the web, instead of just answering | Turn off *Shell* and web search with the icons below the message box, and start a new chat. |
| A *Stop* button does nothing, or Jan won't quit or open again | Jan may be stuck. On Windows, open *Task Manager*, select *Jan* on the *Processes* tab, and click *End task*. On a Mac, use *Force Quit*. Then start Jan again. |
| Very slow answers | Close other programs and plug in your laptop. Ask for short answers. Turn off reasoning. On Windows or Linux, if you only have integrated graphics, turn off the GPU in *Settings > Hardware*. If it's still too slow, use Gemma 3 1B. |
| Your computer freezes, or runs out of memory | Quit Jan to take the model out of memory. Closing its window may not be enough, because Jan can keep running. On Windows, also quit it from its icon in the system tray. Then start it again and use a smaller model. |
| The first answer is slow, but the rest are faster | This is normal. The model has to be loaded into memory first. |

## Reference

- <a href="https://docs.jan.ai/" target="_blank">Jan documentation</a>
- <a href="https://docs.jan.ai/desktop/api-server" target="_blank">Jan's local API server</a>
- <a href="https://github.com/openai/openai-python" target="_blank">OpenAI Python SDK</a>



*Parts of this document were drafted using Claude Opus 5.6.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
