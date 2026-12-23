---
title: "Lab: Running an LLM on a Local Machine"
description: Instructions for running a local LLM with llama.cpp and Jan and calling it from a Python program
keywords: Jan, llama.cpp, local LLM, chat completion API
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Running an LLM on a Local Machine</h1>

<h2>Lab Instructions</h2>

- [Objectives](#objectives)
- [Before You Start](#before-you-start)
- [Part 1: Install Jan, llama.cpp and a Model](#part-1-install-jan-llamacpp-and-a-model)
- [Part 2: Chat with Your Model in Jan](#part-2-chat-with-your-model-in-jan)
- [Part 3: Check the API](#part-3-check-the-api)
- [Part 4: Write Your Report](#part-4-write-your-report)
- [Submitting Your Lab Work on Canvas](#submitting-your-lab-work-on-canvas)
- [Grading Criteria](#grading-criteria)
- [Troubleshooting](#troubleshooting)

## Objectives

By the end of this lab you will be able to:

- Install an LLM [inference](https://www.ibm.com/think/topics/llm-inference) program on a computer and use it to run an LLM.
- Choose a model that fits your computer's resources.
- Use a Python program to call the local model through its *chat completion API*.
- Explain when a local model is a good choice and when a cloud model is better.

## Before You Start

You will use [llama.cpp](https://github.com/ggml-org/llama.cpp), one of the most widely used *inference engines* and [Jan](https://www.jan.ai), a desktop chatbot and model management app. Both are free, open-source programs for running open-weight models. The installation program for Jan will install its own copy of llama.cpp, so you don't need to install it separately. You can use Jan as a chatbot, and also as a *server* that accepts OpenAI style chat completion requests.

You need:

- One of these computers:
  - Windows 10 or newer, or Linux. Either of these processors will work:
    - An  x64 processor that supports AVX2&mdash;most Intel processors made since 2013 and AMD processors made since 2015 do. 
    - Any ARM64 processor.
  - A Mac with Apple Silicon (M1 or newer) and macOS 14 or newer. Jan can't run local models on Intel Macs.
- At least 8 GB of memory (RAM). (16 GB is better.)
- About 15 GB of free disk space.
- `uv`, which you used in CS 212. See <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit02-5-PythonProjects.html" target="_blank">Python Projects</a> in the CS 212 lecture notes.
- The CS 212 lecture notes on the <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html" target="_blank">Chat Completion API</a>.

Note: You do not need a powerful computer or a GPU. A small model runs on an ordinary laptop, just more slowly. Jan's website lists a minimum amount of GPU memory, but that only matters if you want to run models on a GPU.

## Part 1: Install Jan, llama.cpp and a Model

**Note**: You don't need to install llama.cpp separately. It is built into Jan, so installing Jan also installs llama.cpp.

### Install Jan

1. Download Jan from [jan.ai/download](https://www.jan.ai/download), install it, and start it. On Linux, follow [Jan's Linux instructions](https://docs.jan.ai/desktop/install/linux).

2. The first time Jan starts, it sets itself up, which can take a few minutes. Follow the steps on the screen.

3. When Jan offers you a recommended model, accept it. This is a good general-purpose model, made by the developers of Jan and will run on almost any computer. The download is between 2 and 3 GB.

4. Start a new chat, select the model, and send it a short message. The first answer can take a minute, because the model has to be loaded into memory. If you get an answer, Jan is working.

### Add a Second Model

Now add a model that you choose yourself, so you can compare it with the one from Jan.

1. Find out how much memory (RAM) your computer has.
   - Windows: *Settings > System > About*
   - macOS: *Apple menu > About This Mac*
   - Linux: run `free -h`

2. Choose a model:

   | **Your RAM** | **Model** | **Search for this in Jan** | **Download size** |
   | --- | --- | --- | --- |
   | 8 GB, and your computer is slow | Gemma 3 1B | `ggml-org/gemma-3-1b-it-GGUF` | About 1 GB |
   | 8 GB or more | Gemma 4 E2B | `unsloth/gemma-4-E2B-it-GGUF` | About 4 GB |
   | 16 GB or more | Gemma 4 E4B | `unsloth/gemma-4-E4B-it-GGUF` | About 6 GB |

   [Gemma](https://deepmind.google/models/gemma/) is a family of open-weight models made by Google. The number before the `B` is the size of the model in billions of *parameters*. The `E` in E2B and E4B stands for *effective*: these models contain more parameters than the number shows, but they are designed to run about as fast as a model of that size. If the model you choose is too slow, switch to a smaller one.

   Note: These are just suggestions, you may use any model from Jan's catalog or download a .gguf model from [HuggingFace](https://huggingface.co/). 

3. Download the model in Jan:
   - Click *Hub* in the left sidebar. This is Jan's catalog of models.
   - Copy the search text from the table and paste it into the search box. Make sure the name and developer match, because many people post their own versions of these models.
   - Check the label that tells you whether the model fits your computer. If it says *Won't fit*, choose a smaller model.
   - Click *Download*. Jan stores the model in its own data folder, so you don't need to choose a location.

4. Start a new chat, select your second model, and send it the same message you sent the first one.

   Gemma 4 can *reason* (or "think") before it answers. This can improve the answer, but it takes longer. If the model is too slow, click the brain icon below the message box and choose *Off*.

5. Decide which of the two models you will use for the rest of this lab. Go to *Settings > Llama.cpp* and find it in the *Models* section. Write down its name exactly as Jan shows it. You will need it for the Python program in Part 3.

## Part 2: Chat with Your Model in Jan

1. Close programs you aren't using, so the model has more memory.

2. In Jan, go to *Settings > Interface* and turn on *Show token speed*. Now Jan shows the model's speed below each answer, in *tokens* per second.

3. Start a new chat and select the model you decided to use. Turn off web search by clicking the globe icon below the message box. It's on by default, and you want answers that come only from the model. (Later you can turn web search back on.)

4. Ask the model three questions that you make up:
   - One about a **fact** that you can check.
   - One that needs **reasoning**, like a word problem or a logic puzzle.
   - One that asks it to **write** something short, like a short computer program.

   Write down the tokens per second for each answer. You will need them for your report.

5. Take a screenshot that shows at least one of your questions, its answer, and the token speed. Save it as `jan_chat.png`.

6. Find out what hardware the model is using:
   - Windows or Linux: go to *Settings > Hardware* and look at the *GPUs* section. If a GPU is listed and turned on, Jan can use it to run the model. If no GPU is listed, the model runs on your CPU.
   - macOS: Jan uses the GPU that is built into your Mac's Apple Silicon chip.

7. On the *Settings > Hardware* page, click *System Monitor*. Ask your model another question, and watch the System Monitor window while it answers. Take a screenshot of the window and save it as `system_monitor.png`.

8. Ask an online chatbot (Gemini, ChatGPT, Claude, etc.) the same three questions from step 4, so you can compare the answers in your report.

## Part 3: Check the API

Jan can run a *server* on your computer that other programs can send chat completion requests to. Its address is `http://127.0.0.1:1337`. (The number `127.0.0.1` always means "this computer" (its name is *localhost*), so your messages never go out on the internet.)

1. Start the server in Jan:
   - Go to *Settings > Local API Server*.
   - For *Default Model Local API Server*, select the model you decided to use in Part 1.
   - Leave the other settings as they are. The *API Key* should be empty.
   - Click *Start Server* and wait until the button says *Stop Server*. This can take a minute, because Jan loads the model first.

   Note: Keep Jan running until you finish Part 3. If you quit Jan, the server stops, and you will need to start it again.

2. Make a new project and add the OpenAI SDK:

   ```
   uv init --no-package local_llm
   cd local_llm
   uv add openai
   ```

3. In that folder, make a file named `check_setup.py` and copy this program into it. Change the two constants at the top. For `MODEL`, use the model name you wrote down in Part 1.

   ```python
   """Check that Jan's server works, and save the results in evidence.json."""
   
   import json
   import platform
   import time
   
   from openai import OpenAI
   
   STUDENT_NAME = "Your Name"
   MODEL = "your-model-name"
   
   SERVER = "http://127.0.0.1:1337/v1"
   
   # Jan doesn't need an API key, but the SDK requires one.
   client = OpenAI(base_url=SERVER, api_key="not-needed")
   
   # Get the names of the models that Jan can use.
   available_models = []
   for model in client.models.list():
       available_models.append(model.id)
   print("Models:", available_models)
   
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
   print("Answered in", seconds, "seconds. Saved evidence.json.")
   ```

   Notes: 

   - This is essentially the same OpenAI SDK code you saw in the CS 212 <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html#make-a-request" target="_blank">Chat Completion API</a> notes. The main difference is that `base_url` is the address of your own computer instead of OpenRouter. You don't need a `.env` file, because there is no API key to keep secret.
   - The brain icon button in the Jan app only controls reasoning in Jan's own chat window. A program that uses the server has to turn reasoning off itself, which is what the `extra_body` argument does.

4. Run it:

   ```
   uv run check_setup.py
   ```

   You should see a list of your models, a short poem with your name, and a new file named `evidence.json`. Open the file and look at what the API sent back. Don't edit it.

   If the program ends with a connection error, the server isn't running. If it says the model wasn't found, compare `MODEL` with the names in the list that the program printed.

`evidence.json` holds your name, your operating system version, the names of the models in Jan, and the model's answer. It contains nothing else about your computer.

## Part 4: Write Your Report

Put your report in the project's `README.md` file. Write it in your own words. One page is plenty. Use these three headings:

1. **My Computer and Model**
   - Your computer's RAM, its processor, and its GPU if it has one.
   - The model you used and why you chose it.
   - The tokens per second for each of your three questions, and whether Jan could use a GPU or only the CPU.
2. **Local Model vs. Online Chatbot**
   - Your three questions, and the name of the online chatbot you used.
   - For each question, which answer was better and why. Include any mistakes you found.
3. **When I Would Use a Local Model**
   - One situation where a local model is the better choice, and one where a cloud model is better. Give a reason for each, based on what you saw in this lab.

## Submitting Your Lab Work on Canvas

No code review is needed for this lab assignment.

Submit a zip file of your `local_llm` folder, or a link to your GitHub repository. Use exactly these file names, because some of the grading is automated:

| **File** | **From** |
| --- | --- |
| `jan_chat.png` and `system_monitor.png` | Part 2 |
| `check_setup.py` and `evidence.json` | Part 3 |
| `README.md` | Part 4 |
| `pyproject.toml` and `uv.lock` | Made by `uv` |

**Don't include the `.venv` folder.**

Your instructor may ask you to run `check_setup.py` and show your model working in Jan.

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| **Setup and Chat** | **24** |
| `evidence.json` shows Jan's server running, the model available, and a response from the API | 10 |
| Screenshot shows a chat in Jan with your own question, the model's answer, and the token speed | 8 |
| Screenshot shows Jan's System Monitor | 6 |
| **Report** | **16** |
| Describes your computer, your model, and the speeds you measured | 6 |
| Compares the local and online answers to your three questions | 6 |
| Gives a situation that suits a local model and one that suits a cloud model, with reasons | 4 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| Connection error, or "could not connect" | Jan's server isn't running. Start Jan, go to *Settings > Local API Server*, and click **Start Server**. |
| The model isn't found | Look at the list of models that `check_setup.py` prints. The value of `MODEL` must match a name in that list. |
| Very slow answers | Close other programs and plug in your laptop. Ask for short answers. Turn off reasoning. If it's still too slow, use Gemma 3 1B. |
| Your computer freezes, or runs out of memory | Quit Jan to take the model out of memory. Then start it again and use a smaller model. |
| The first answer is slow, but the rest are faster | This is normal. The model has to be loaded into memory first. |

When you are done with the course, you can free up disk space by deleting your models. In Jan, go to *Settings > Llama.cpp* and click the trash icon next to each model.

## Reference

- <a href="https://docs.jan.ai/" target="_blank">Jan documentation</a>
- <a href="https://docs.jan.ai/desktop/api-server" target="_blank">Jan's local API server</a>
- <a href="https://github.com/openai/openai-python" target="_blank">OpenAI Python SDK</a>



*Parts of this document were drafted using Claude Opus 5.6.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
