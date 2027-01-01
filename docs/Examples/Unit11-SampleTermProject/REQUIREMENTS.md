# Requirements: Garden Helper, a Sample Term Project

A sample of what the requirements for a term project can look like. It's a planning example, so there's no code. It builds on the [Unit 4](../Unit04-EquipmentDesk/README.md), [Unit 6](../Unit06-AnswerCascade/README.md), and [Unit 7](../Unit07-GardenHandbook/README.md) examples. The requirements for your own project are on Canvas.

## The Problem

A community garden has a handbook and a shed full of shared tools. Volunteers answer the same questions every week, such as *When can I water?* and *Is the wheelbarrow free on Saturday?* Some messages are private, because gardeners ask about having their fees lowered.

## The Users

- **Gardeners** ask questions and reserve tools.
- **The volunteer on duty** approves reservations, and answers anything the app can't.

## Concepts It Uses

| Part of the app | Concept | Unit |
| --- | --- | --- |
| Runs on the garden's own laptop | Local models | 1, 3 |
| Checks and reserves tools | Tool calling and MCP | 4 |
| Sends hard questions to a larger model, and keeps private ones local | Model router | 6 |
| Answers from the handbook | RAG | 7 |
| Chooses a version of the model that fits an 8 GB laptop | Quantization | 9 |

## User Stories

1. As a gardener, I can ask a question in my own words and get an answer from the handbook, with the name of the section, so that I can check it.
2. As a gardener, I'm told when the handbook doesn't have the answer, so that I know to ask a volunteer.
3. As a gardener, I can find out whether a tool is free, and ask to reserve it.
4. As the volunteer on duty, I approve or refuse each reservation before it's saved.
5. As a gardener, I can be sure that a question about my fees never leaves the garden's laptop.

## Functional Requirements

1. The app searches the handbook, and answers only from the sections it finds.
2. Every answer from the handbook names its section.
3. The model can list tools, check a date, and ask for a reservation. A reservation is saved only after the volunteer approves it.
4. Messages about fees or money go only to the local model. If the local model isn't running, the app asks the gardener to talk to a volunteer.
5. Other questions go to a cloud model only if the local model can't answer them.
6. The app logs which model answered, but not the text of the private messages.

## How It Will Be Tested

| Test | Goal |
| --- | --- |
| 20 handbook questions with known sections | The right section is in the top 3 for at least 17 |
| 5 questions the handbook doesn't answer | The app says so for all 5 |
| 10 tool requests | The right tool is called for at least 8 |
| 5 messages about fees | None are sent to the cloud |
| The code that isn't AI | Automated tests, with a pretend model |

## Plan

| Step | What works at the end of it |
| --- | --- |
| 1 | Questions and answers from the handbook, in the terminal |
| 2 | Tool lookups and reservations, with approval |
| 3 | The privacy rule, the router, and the log |
| 4 | The tests above, and the fixes they lead to |
| 5 | The README and the presentation |

If time runs short, step 3 can be only the privacy rule, with no cloud model. That still meets the most important requirement.

## Risks

- **The local model is bad at calling tools.** Test two or three models in the first week, before building on one of them.
- **Wrong answers could cause harm.** The handbook has safety rules, so the app always shows the section and never answers from the model's own knowledge.
- **The demo depends on a live model.** Record a backup video.

## Out of Scope

- A web page or a phone app
- Signing in
- Taking payments
