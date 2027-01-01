# Requirements: Model Fit

A command-line program that predicts whether a model will fit on a computer and how fast it can run, then measures a real model to check the prediction.

## Concepts It Illustrates

From [Intro to Using Local Models](../../LectureNotes/CS213-Unit01-1-LocalModels.md):

- Estimating a model's size from its parameters and quantization
- The rule of thumb that a model should use no more than half of your RAM
- Why memory speed limits tokens per second
- Calling a local server with the OpenAI SDK, and turning off reasoning

## How It Compares with Lab 1

| | **[Lab 1](../../Labs/Lab01-LocalLLM/CS213-Lab01-LocalModels.md)** | **This example** |
| --- | --- | --- |
| Goal | Get a model running and compare two models | Predict how a model will run before you download it |
| Speed | Read from the chat window | Measured by a program |
| API call | One complete answer | A streamed answer, so that each part can be timed |

## Functional Requirements

1. The `estimate` command takes the number of parameters, the computer's RAM, and its memory speed. For F16, Q8_0, Q4_K_M, and Q2_K it shows the model's size, whether it fits, and the fastest possible speed.
2. The `measure` command sends a prompt to a model on a local server and shows the time to first token and the tokens per second.
3. `measure` loads the model with a short prompt first, so that loading time isn't counted.
4. If it's given the file size and memory speed, `measure` compares the real speed with the estimated limit.
5. If the server isn't running, or the model name is wrong, the program says so in plain words. For a wrong name, it lists the names that will work.

## Acceptance Criteria

- An 8B model at Q4_K_M is estimated at 4.9 GB. It fits in 16 GB of RAM but not in 8 GB.
- A 5 GB model with a memory speed of 100 GB per second has an estimated limit of 20 tokens per second.
- The time to first token isn't included in the tokens per second.
- The tests run without a server.

## Out of Scope

- Detecting the computer's RAM or memory speed
- Graphics cards with their own memory
- Judging the quality of the answers
