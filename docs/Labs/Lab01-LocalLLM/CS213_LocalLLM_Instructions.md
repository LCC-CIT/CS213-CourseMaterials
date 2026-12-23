---
title: "Lab: Running an LLM on Your Own Computer"
description: Instructions for running a local LLM with Ollama and calling it from a Python program
keywords: Ollama, local LLM, chat completion API
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab: Running an LLM on Your Own Computer</h1>

**40 points**

- [Objectives](#objectives)
- [Before You Start](#before-you-start)
- [Part 1: Install Ollama and a Model](#part-1-install-ollama-and-a-model)
- [Part 2: Chat in the Terminal](#part-2-chat-in-the-terminal)
- [Part 3: Check the API](#part-3-check-the-api)
- [Part 4: Write a Chat Program](#part-4-write-a-chat-program)
- [Part 5: Write Your Report](#part-5-write-your-report)
- [Submitting Your Lab Work on Canvas](#submitting-your-lab-work-on-canvas)
- [Grading Criteria](#grading-criteria)
- [Troubleshooting](#troubleshooting)

## Objectives

By the end of this lab you will be able to:

- Install and run an LLM on your own computer, with no account, API key, or cost.
- Choose a model that fits your computer's memory.
- Call the local model from a Python program through its *chat completion API*.
- Explain when a local model is a good choice and when a cloud model is better.

## Before You Start

You will use <a href="https://ollama.com/" target="_blank">Ollama</a>, a free program that downloads and runs open-weight models. It also runs a *server* on your computer that accepts the same kind of chat completion requests as OpenAI and OpenRouter.

You need:

- Windows 10 (22H2) or newer, macOS 14 or newer, or Linux.
- About 10 GB of free disk space.
- `uv`, which you used in CS 212. See <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit02-5-PythonProjects.html" target="_blank">Python Projects</a>.
- The CS 212 lecture notes on the <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html" target="_blank">Chat Completion API</a>.

You do **not** need a powerful computer or a GPU. A small model runs on an ordinary laptop, just more slowly. Your grade doesn't depend on how fast your computer is or how good the model's answers are.

**If your computer can't run Ollama**, contact your instructor early in the week to arrange another computer.

## Part 1: Install Ollama and a Model

1. Download Ollama from <a href="https://ollama.com/download" target="_blank">ollama.com/download</a>, install it, and start it.

2. Open a **new** terminal and check that it is installed:

   ```
   ollama --version
   ```

3. Find out how much memory (RAM) your computer has.
   - Windows: *Settings > System > About*
   - macOS: *Apple menu > About This Mac*
   - Linux: run `free -h`

4. Choose a model:

   | **Your RAM** | **Model** | **Download size** |
   | --- | --- | --- |
   | Less than 8 GB | `llama3.2:1b` | 1.3 GB |
   | 8 GB | `llama3.2:3b` | 2.0 GB |
   | 16 GB or more | `llama3.2:3b` or `gemma3:4b` | 2.0 GB or 3.3 GB |

   The number before the `b` is the size of the model in billions of *parameters*. If the model you choose is too slow, switch to a smaller one.

   You may use a different model, but not one with `cloud` in its name. Those run on Ollama's servers, not on your computer. Avoid "thinking" models on a slow computer, because they write a lot of hidden text before they answer.

5. Download the model. Use the name you chose:

   ```
   ollama pull llama3.2:3b
   ```

## Part 2: Chat in the Terminal

1. Close programs you aren't using, then start a chat:

   ```
   ollama run llama3.2:3b
   ```

2. Type `/set verbose` and press Enter. Now Ollama shows timing information after each answer. The *eval rate* is the speed of the model in *tokens* per second.

3. Ask the model three questions that you make up:
   - One about a **fact** that you can check.
   - One that needs **reasoning**, like a word problem or a logic puzzle.
   - One that asks it to **write** something short.

   Write down the eval rate for each answer. You will need it for your report.

4. While the chat is still open, open a second terminal and run:

   ```
   ollama ps
   ```

   This lists the models that are in memory. The *PROCESSOR* column shows whether the model is using your CPU, your GPU, or both.

5. Take a screenshot that shows at least one of your questions with its answer, and the output of `ollama ps`. Save it as `terminal_chat.png`. If they don't fit in one screenshot, take two and name the second one `ollama_ps.png`.

6. Ask an online chatbot (Gemini, ChatGPT, Claude, etc.) the same three questions, so you can compare the answers in your report.

7. Type `/bye` to end the terminal chat.

## Part 3: Check the API

Ollama's server runs in the background at `http://localhost:11434`. The name *localhost* means "this computer", so your messages never go out on the internet.

1. Make a new project and add the OpenAI SDK:

   ```
   uv init --no-package local_llm
   cd local_llm
   uv add openai
   ```

2. In that folder, make a file named `check_setup.py` and copy this program into it. Change the two constants at the top.

   ```python
   """Check that Ollama works, and save the results in evidence.json."""

   import json
   import platform
   import time
   from urllib.request import urlopen

   from openai import OpenAI

   STUDENT_NAME = "Your Name"
   MODEL = "llama3.2:3b"

   SERVER = "http://localhost:11434"


   def get_json(path):
       """Get information from the Ollama server as a dictionary."""
       with urlopen(SERVER + path) as reply:
           return json.load(reply)


   # Ollama ignores the API key, but the SDK requires one.
   client = OpenAI(base_url=SERVER + "/v1", api_key="ollama")

   print("Asking", MODEL, "a question. The first answer can take a minute...")
   start = time.time()
   response = client.chat.completions.create(
       model=MODEL,
       messages=[
           {"role": "user", "content": f"Write a two-line poem for {STUDENT_NAME}."}
       ],
   )
   seconds = round(time.time() - start, 1)

   installed_models = []
   for model in get_json("/api/tags")["models"]:
       installed_models.append(model["name"])

   evidence = {
       "student": STUDENT_NAME,
       "computer": platform.platform(),
       "ollama_version": get_json("/api/version")["version"],
       "model": MODEL,
       "installed_models": installed_models,
       "loaded_models": get_json("/api/ps")["models"],
       "seconds": seconds,
       "response": response.model_dump(),
   }

   with open("evidence.json", "w", encoding="utf-8") as file:
       json.dump(evidence, file, indent=2)

   print(response.choices[0].message.content)
   print("Answered in", seconds, "seconds. Saved evidence.json.")
   ```

3. Run it:

   ```
   uv run check_setup.py
   ```

   You should see a short poem with your name, and a new file named `evidence.json`. Open the file and look at what the API sent back. Don't edit it.

`evidence.json` holds your name, your operating system version, the names of the models you have installed, and the model's answer. It contains nothing else about your computer.

## Part 4: Write a Chat Program

In the same project, write a program named `local_chat.py` that lets the user have a conversation with your local model. The <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html#multi-turn-chats" target="_blank">Multi-Turn Chats</a> section of the CS 212 lecture notes is a good starting point. `check_setup.py` shows how to connect to Ollama.

Your program must:

1. **Call your local model** using the chat completion API, and print its reply.
2. **Have a system prompt** that gives the assistant a specific job. Examples: a Python tutor that gives hints but not answers, a trail guide for Oregon hikes, or a character in a story. Don't just use "You are a helpful assistant."
3. **Remember the conversation.** The user can ask a follow-up question, like "Can you explain that more simply?", and get an answer that makes sense.
4. **Show how many seconds each reply took.**
5. **Handle errors.** If Ollama isn't running, or the model name is wrong, the program prints a helpful message. It doesn't crash with a traceback. (Hint: the SDK raises an `openai.APIError` for both of these problems.)
6. **Save the conversation** when the user types `quit`. Save it in a file named `chat_log.json` in this form:

   ```json
   {
     "model": "llama3.2:3b",
     "messages": [
       {"role": "system", "content": "You are a patient Python tutor..."},
       {"role": "user", "content": "What is a loop?"},
       {"role": "assistant", "content": "A loop repeats..."}
     ]
   }
   ```

Follow the <a href="https://lcc-cit.github.io/CS212-CourseMaterials/Labs/PythonStyleAndBestPracticesChecklist.html" target="_blank">Python style and best practices</a> for this course.

**Test your program:**

- Have a conversation with **at least four** user messages. At least one must be a follow-up that only makes sense if the model remembers what was said before. Then type `quit` and keep the `chat_log.json` file to hand in.
- Change the model name to one that doesn't exist, and check that you get your own error message. Then change it back.
- Quit Ollama, and check that you get your own error message. (Windows: right-click the Ollama icon in the system tray. macOS: use the Ollama icon in the menu bar. Linux: `sudo systemctl stop ollama`.) Then start it again.

**Note**: It's ok to use AI to assist you with your coding, but you should be able to explain how your program works.

## Part 5: Write Your Report

Put your report in the project's `README.md` file. Write it in your own words. One page is plenty. Use these three headings:

1. **My Computer and Model**
   - Your computer's RAM, its processor, and its GPU if it has one.
   - The model you used and why you chose it.
   - The eval rate for each of your three questions, and whether the model ran on the CPU, the GPU, or both.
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
| `terminal_chat.png` (and `ollama_ps.png`, if you needed it) | Part 2 |
| `check_setup.py` and `evidence.json` | Part 3 |
| `local_chat.py` and `chat_log.json` | Part 4 |
| `README.md` | Part 5 |
| `pyproject.toml` and `uv.lock` | Made by `uv` |

**Don't include the `.venv` folder.**

Your instructor may ask you to run your program and explain how it works.

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| **Setup and Terminal Chat** | **12** |
| `evidence.json` shows Ollama running, the model installed, and a response from the API | 5 |
| Screenshot shows a terminal chat with your own question and the model's answer | 4 |
| Screenshot shows `ollama ps` with the model in memory | 3 |
| **Chat Program** | **20** |
| Calls the local model with the chat completion API and prints the reply | 4 |
| System prompt gives the assistant a specific job | 3 |
| Sends the conversation history, so the model can answer follow-up questions | 4 |
| Shows how many seconds each reply took | 2 |
| Prints a helpful message when Ollama isn't running or the model name is wrong | 3 |
| `chat_log.json` has at least four user messages, including a follow-up | 2 |
| Follows Python coding conventions and best practices | 2 |
| **Report** | **8** |
| Describes your computer, your model, and the speeds you measured | 3 |
| Compares the local and online answers to your three questions | 3 |
| Gives a situation that suits a local model and one that suits a cloud model, with reasons | 2 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| `ollama` is not recognized, or command not found | Close the terminal and open a new one. If that doesn't work, start the Ollama app, then try again. |
| Connection error, or "could not connect" | Ollama isn't running. Start the Ollama app. On Linux, run `ollama serve` in another terminal. |
| `model ... not found` | Run `ollama list`. The name in your program must match a name in the list. |
| Very slow answers | Close other programs and plug in your laptop. Ask for short answers. If it's still too slow, use `llama3.2:1b`. |
| Your computer freezes, or runs out of memory | Use a smaller model. Run `ollama stop` followed by the model name to take a model out of memory. |
| The first answer is slow, but the rest are faster | This is normal. The model has to be loaded into memory first. |

When you are done with the course, you can free up disk space with `ollama rm` followed by the model name.

## Reference

- <a href="https://docs.ollama.com/" target="_blank">Ollama documentation</a>
- <a href="https://ollama.com/library" target="_blank">Ollama model library</a>



*Parts of this document were drafted using Claude Opus 5.5.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
