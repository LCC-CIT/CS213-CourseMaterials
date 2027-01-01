# Requirements: Answer Cascade

A program that answers arithmetic word problems with the smallest model that seems sure of its answer. It asks a small local model the same question three times. If the answers don't agree, it moves up to a larger model, and a cloud model is the last step.

## Concepts It Illustrates

From [Model Routers](../../LectureNotes/CS213-Unit06-1-ModelRouters.md) and [Building a Router](../../LectureNotes/CS213-Unit06-2-BuildingARouter.md):

- Cascades, one of the ways to decide which model to use
- One interface for local and cloud models, with LiteLLM
- A privacy rule that fallbacks have to follow
- Logging, and estimating cost from token counts
- Comparing the result with always using one model

## How It Compares with Lab 5

| | **[Lab 5](../../Labs/Lab05-ModelRouter/CS213-Lab05-ModelRouter.md)** | **This example** |
| --- | --- | --- |
| When it decides | Before calling a model, by looking at the prompt | After calling a model, by looking at its answers |
| How it decides | Rules that you write | Whether three answers agree |
| Main cost | A rule can send a prompt to the wrong model | Every question is asked several times |

## Functional Requirements

1. The models, their prices, and the order to try them in are in `settings.toml`.
2. Each local model is asked the question three times. If all three answers match, the program stops there. Both numbers can be changed in `settings.toml`.
3. If the answers don't match, or the model fails, the program moves to the next model.
4. The cloud model is asked only once, because it costs money.
5. A question marked private is never sent to the cloud, even if every local model fails.
6. If no model was sure, the program shows the last answer it got and says that it isn't sure.
7. Every question is logged with the model that answered, what each step did, the time, and the cost. The text of a private question isn't logged.
8. The `compare` command runs the test problems with the cascade, and then with each model by itself.

## Acceptance Criteria

- When the small model's three answers agree, no other model is called.
- When the small model's server is off, the next model answers.
- A private question with no local answer ends with a message, not a cloud call.
- The tests run without a model or an API key.

## Out of Scope

- Questions that don't have a number for an answer. Comparing text answers is harder.
- Streaming
