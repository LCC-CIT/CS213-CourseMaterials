---
title: Midterm Study Guide
description: A short study guide covering weeks 1 through 4 of CS 213.
keywords: midterm, study guide, cheat sheet
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>CS 213 Midterm Study Guide</h1>

[TOC]

The midterm covers weeks 1&ndash;4. It's closed book, but you may bring one 8&frac12; &times; 11 sheet of notes. You can use this guide as a starting point for your sheet.

## Local vs. Cloud Models

- *Inference*: running a model to get answers from it. *Local inference* runs on a computer you control.
- *Open-weight* model: the weights are published, so you can download and run it (Gemma, Qwen, Mistral). It isn't always *open source*, because the training data usually isn't published. *Proprietary* models are only available through the cloud.

| | Local | Cloud |
|---|---|---|
| Privacy | prompts stay on your computer | sent to a company's servers |
| Cost | no charge per request | subscription or charge per token |
| Internet | only to download the model | always needed |
| Limits | no rate limits | rate limits and usage caps |
| Quality | more mistakes on facts and hard reasoning | most capable models |

- Local fits private data, no reliable internet, or many simple requests. Cloud fits strong reasoning, broad knowledge, or very long documents.
- *Inference engine* (llama.cpp, MLX, ONNX Runtime) loads the model and generates tokens. *App or server* (LM Studio, Jan, Ollama, Foundry Local) gives you a way to use the engine.

*Sources: [Intro to Using Local Models](CS213-Unit01-1-LocalModels.md)*

## Hardware and Model Size

- The whole model has to fit in memory: *RAM* (used by the CPU), *VRAM* (on a graphics card; faster, but usually less of it), or *unified memory* (shared by the CPU and GPU, as on Apple Silicon).
- Rule of thumb: the model file should be no bigger than about half of your RAM. The operating system and the *context* need memory too.
- A GPU is best if the model fits in its memory. A CPU always works, but is slow for larger models. An *NPU* uses little power, but a program has to be written to use it.

| Estimate | Formula | Example |
|---|---|---|
| Fastest speed (tokens/sec) | memory speed &divide; model size | 100 GB/s &divide; 5 GB = 20 |
| File size (GB) | billions of parameters &times; bits per parameter &divide; 8 | 8 &times; 4.9 &divide; 8 = 4.9 |

- *Parameters* (the "8B" in a name): more means better answers, more memory, and less speed. *E4B* = effective size. *A4B* = active parameters in a *mixture of experts* model; all of its parameters still have to fit in memory.
- *Quantization* stores each parameter with fewer bits: a smaller, faster model with slightly lower quality. `Q4_K_M` is a good default.
- *Base* models only predict the next token. *Instruction-tuned* models (`it`, `instruct`, `chat`) follow instructions. *Reasoning* models think first, which takes longer. *Multimodal* models accept images or audio.
- Choosing a model: check your memory, decide what it has to do, pick the largest 4-bit model that fits, and test it with your own questions.

*Sources: [Intro to Using Local Models](CS213-Unit01-1-LocalModels.md)*

## Calling a Local Model

Only three things change from a cloud model: the address, the API key, and the model name.

```python
from openai import OpenAI
client = OpenAI(base_url="http://127.0.0.1:1234/v1",  # LM Studio
                api_key="not-needed")                 # any text will do
response = client.chat.completions.create(
    model="google/gemma-3-1b",        # must match a name on the server
    messages=[{"role": "user", "content": "Hello"}])
print(response.choices[0].message.content)
```

- `127.0.0.1` (*localhost*) means "this computer". The *port* (1234) identifies the program that gets the request.
- The server has to be running. `client.models.list()` gets the names of the models.

*Sources: [Intro to Using Local Models](CS213-Unit01-1-LocalModels.md#calling-a-local-model-from-a-program)*

## Coding Agents

- *Agent loop*: the model asks for a tool, the harness runs it, and the result goes back to the model. This repeats until the job is done.
- *Harness*: the program around the model. It runs the tools, checks permissions, and decides what goes in the context.

| Part | What it does |
|---|---|
| Instruction file (`AGENTS.md`, `CLAUDE.md`) | project rules loaded at the start of every session |
| Permission mode | what the agent can do without asking: ask each time, allow some actions, or plan only |
| Allow and deny lists | commands and files that are always or never permitted |
| Sandbox or container | limits the damage an agent can do |
| Skill or custom command | reusable instructions for a job you do often |
| Hook | runs automatically at a set point, such as the tests after each edit |
| Subagent | a helper with its own context and tools |
| MCP server | gives the agent more tools |

- *Prompt injection*: text in a web page or file that tries to give the agent instructions. Keep secrets where the agent can't read them.
- *Context window*: everything the model can see at once. *Compaction* summarizes a long session to make room. Start a fresh session for a new task, and hand off with a written plan.
- Claude Code can use a local model through LM Studio's server. It needs a long context (25,000 tokens or more), a model that is good with tools, and a fast computer. On a slower computer, use a small open-weight model through a service like OpenRouter instead. Your code is then sent to the cloud.

*Sources: [AI-Assisted and Agentic Coding](CS213-Unit02-1-AgenticCoding.md)*

## Agents on Existing Code

- Have the agent explore and explain the code before it changes anything. Check the explanation, then ask for a plan.
- *Characterization tests* record what the code does now, so you can tell if a change breaks it. Write them before you change the code.
- Workflow: issue &rarr; branch &rarr; pull request &rarr; review &rarr; merge.
- *Continuous integration* (CI), such as GitHub Actions, runs the tests and linter on every push or pull request.
- `git worktree` checks out separate branches in separate folders, so agents can work in parallel without editing the same files.
- Use a fresh session or a different agent as a reviewer. Watch for tests that were weakened to make them pass. You are responsible for the code you merge.

*Sources: [Managing a Coding Agent](CS213-Unit02-2-ManagingCodingAgents.md)*

## Local Inference in an App

| | Server | Library |
|---|---|---|
| How | HTTP requests to LM Studio or Ollama | the model loads inside your program (`llama-cpp-python`) |
| Good | several apps can share a model; easy to change models | the user doesn't have to run a separate program |
| Bad | the user has to install and start it | your app handles loading, memory, and setup |

- Keep the server address and model name in a settings file, not in the code.
- Plan for local problems: the server isn't running, the model isn't loaded, or the first answer is slow while the model loads. A wrong model name may still get an answer from whichever model is loaded, so check the name yourself.
- *Local first*: fall back to a cloud model only when needed, and tell users when their data leaves their computer.
- *Streaming* (`stream=True`) shows the answer in chunks as it's generated. It doesn't make the model faster, but the wait feels shorter.
- *Time to first token* = the delay before the answer starts. *Tokens per second* = the speed after that.
- Async requests let your app send several at once, but a local server may only handle one or a few at a time.
- The message list grows with every turn. Trim or summarize old turns to save memory and stay within the context length.

*Sources: [Integrating Local Inference into an App](CS213-Unit03-1-LocalInferenceInApps.md), [Running a Model Inside Your App](CS213-Unit03-2-RunningModelsInYourApp.md)*

## Structured Output

Asking for JSON in a prompt is only a request. With a *JSON schema*, the server uses *constrained decoding*: the model can only pick tokens that fit the schema.

```python
from pydantic import BaseModel, Field
class Event(BaseModel):
    title: str
    cost: float = Field(ge=0)
response = client.chat.completions.create(
    model=MODEL, messages=messages,
    response_format={"type": "json_schema", "json_schema": {
        "name": "event", "strict": True,
        "schema": Event.model_json_schema()}})
event = Event.model_validate_json(response.choices[0].message.content)
```

- The schema guarantees the format, not the facts. A small model can fill it with nonsense, so validate the answer and handle `ValidationError`.

*Sources: [Integrating Local Inference into an App](CS213-Unit03-1-LocalInferenceInApps.md)*

## Function Calling

The model never runs a function. It replies with a *tool call*, your program runs the function, and you send back the result.

```python
for step in range(MAX_STEPS):                 # step limit
    response = client.chat.completions.create(
        model=MODEL, messages=messages, tools=tools)
    message = response.choices[0].message
    messages.append(message.model_dump(exclude_none=True))
    if not message.tool_calls:                # final answer
        break
    for call in message.tool_calls:           # may be more than one
        result = run_tool(call.function.name,
                          json.loads(call.function.arguments))
        messages.append({"role": "tool",
                         "tool_call_id": call.id, "content": result})
```

- A *tool definition* has a name, a description, and a JSON schema for the parameters. The model uses the description to decide when to call the tool.
- *Parallel calls*: several calls in one reply. Each one needs a result with its own `tool_call_id`, even if it failed.
- *Multi-step*: each result helps the model decide on the next call.
- `tool_choice`: `"auto"` (the model decides), `"required"` (it must use a tool), or `"none"`.
- Send errors back to the model so it can try again.
- Common problems with small models: made-up tools, bad arguments, and calling tools when they aren't needed.
- Measure with a test set: did the model pick the right tool, send valid arguments, and finish the task?
- Safety: validate arguments, and ask the user before running a tool that changes something.

*Sources: [Function Calling](CS213-Unit04-1-FunctionCalling.md)*

## Model Context Protocol (MCP)

- *Host*: the AI app (LM Studio, Claude Code). *Client*: the part of the host that connects to one server. *Server*: offers tools and data. Messages use *JSON-RPC*.

| A server can offer | What it is | Who chooses it |
|---|---|---|
| Tool | a function that does something | the model |
| Resource | data to read, such as a file or record | the host app |
| Prompt | a template | the user |

| Transport | How it works | Use it for |
|---|---|---|
| stdio | the client starts the server as a program and uses its input and output | servers on the same computer |
| Streamable HTTP | the client sends HTTP requests to the server's address | remote servers, or several clients |

```python
from mcp.server import MCPServer
server = MCPServer("Equipment Desk")

@server.tool()
def check_item(item_id: str) -> str:
    """Check whether an item is available."""   # the description
    return "available"

@server.resource("desk://policy")
def policy() -> str:
    """The rules for borrowing equipment."""
    return "A loan is 7 days or less."

server.run("streamable-http", host="127.0.0.1", port=8000)
```

- The Python SDK makes a tool's schema from its type hints and its description from the docstring.
- A client for several servers combines their tool lists. Add the server's name to each tool's name to avoid clashes. Too many tools confuse a small model.
- LM Studio is an MCP host. Its servers are listed in `mcp.json`. The *MCP Inspector* tests a server without a model.
- Security: a server runs with your permissions, so only install ones you trust. In *tool poisoning*, a tool's description hides instructions for the model. Limit access with read-only modes and tokens that have only the permissions they need.

*Sources: [MCP and Local Models](CS213-Unit04-2-McpAndLocalModels.md)*

## Check Yourself

1. A model has 12 billion parameters and uses 4.9 bits for each one. About how big is the file? Is it a good fit for a computer with 16 GB of RAM?
2. A model file is 4 GB, and the computer's memory moves 60 GB per second. What is the fastest speed you could expect?
3. What three things do you change to point a program at a local model instead of a cloud model?
4. Why would you write characterization tests before an agent changes existing code?
5. Your app uses a JSON schema, and every answer is valid JSON. Why do you still need to check the answers?
6. In a tool-calling loop, what runs the function? What has to be in the message that returns the result?
7. When would you use Streamable HTTP instead of stdio?
8. You want to give a model a document to read, and a way to send an email. Which should be a resource, and which should be a tool? Which one should ask the user first?

<details>
<summary>Answers</summary>
<ol>
<li>12 &times; 4.9 &divide; 8 = 7.35 GB. It's just under half of 16 GB, so it should fit, but it may be slow.</li>
<li>60 &divide; 4 = 15 tokens per second.</li>
<li>The address (<code>base_url</code>), the API key, and the model name.</li>
<li>They record what the code does now, so you can see whether the change broke anything.</li>
<li>The schema only guarantees the format. The values can still be wrong.</li>
<li>Your program runs it, not the model. The message needs the role <code>tool</code>, the matching <code>tool_call_id</code>, and the result.</li>
<li>When the server is on another computer, or when several clients use it.</li>
<li>The document is a resource and sending email is a tool. Sending an email changes something, so it should ask first.</li>
</ol>
</details>



*Drafted using Claude Opus 5.6*

---

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2027</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>.

---
