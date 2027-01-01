# Requirements: Event Extractor

An app that reads an event announcement, such as a post from a college bulletin board, and turns it into data for a calendar. It uses a local model, and it can test several models on the same set of announcements.

## Concepts It Illustrates

From [Integrating Local Inference into an App](../../LectureNotes/CS213-Unit03-1-LocalInferenceInApps.md) and [Running a Model Inside Your App](../../LectureNotes/CS213-Unit03-2-RunningModelsInYourApp.md):

- Keeping the server address and model name in a settings file
- Problems that only local models have, such as a server that isn't running
- Enforcing a JSON schema, then validating the answer
- Streaming, and sending several requests at once
- Comparing models on your own test set

## How It Compares with Lab 3

| | **[Lab 3](../../Labs/Lab03-LocalInferenceApp/CS213-Lab03-LocalInferenceApp.md)** | **This example** |
| --- | --- | --- |
| Starting point | An app that uses a cloud model | A new app, written for a local model |
| The model's job | Classify: choose from a list | Extract: find details in the text, and work out dates |
| Validation | The value is on the list | The date and time are real ones |

## Functional Requirements

1. The server address, model name, and timeout are in `settings.toml`, not in the code.
2. Before the first request, the app checks that the server is running and that the model's name is on the server's list.
3. An event has a title, a date, a start time, a place, and a cost. The app sends this as a JSON schema, so the server constrains the answer.
4. The app validates every answer. February 30 matches the schema's pattern, but it has to be rejected.
5. The `add` command shows the event, then streams an invitation to it.
6. The `compare` command runs each model on the test set twice, once with only a prompt and once with the schema. It shows the number of valid answers, the number of correct fields, and the time.
7. `compare` can send several requests at once, and the user chooses how many.

## Acceptance Criteria

- "This Friday", in an announcement posted on Monday, January 11, 2027, is expected to be 2027-01-15.
- An answer that isn't valid is counted in `compare`, and doesn't stop the program.
- With `--at-once 2`, there are never more than two requests running.
- The tests run without a server.

## Out of Scope

- Adding events to a real calendar
- Events that repeat, or that last more than one day
- Falling back to a cloud model. See the Unit 6 example.
