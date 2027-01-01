# Requirements: Lost and Found

A project that fine-tunes a very small model to do one job: turn a casual message about a lost item into a tag in a fixed format, such as `UMBRELLA | RED | LIBRARY | TUE`. Then it compares the fine-tuned model with the original one.

## Concepts It Illustrates

From [Introduction to Fine-Tuning](../../LectureNotes/CS213-Unit08-1-FineTuning.md) and [The Fine-Tuning Workflow](../../LectureNotes/CS213-Unit08-2-FineTuningWorkflow.md):

- A task that suits fine-tuning: one job, with a strict format
- Chat-format data, with training, validation, and test sets
- LoRA, and how few weights it trains
- Training and validation loss
- Merging the adapter, converting to GGUF, and comparing with the original

## How It Compares with Lab 7

| | **[Lab 7](../../Labs/Lab07-FineTuning/CS213-Lab07-FineTuning.md)** | **This example** |
| --- | --- | --- |
| Task | A task or style that you choose | Lost-and-found tags |
| Model | 1 to 4 billion parameters | 135 million parameters |
| Where it trains | The class workstations or Kaggle | Any laptop, in several minutes |
| Data | You write it or collect it | Made by a program from word lists |
| Scoring | You compare the answers | A program checks each part of the tag |

## Functional Requirements

1. A program makes 400 training examples and 40 validation examples in chat format. Running it again makes the same examples.
2. The 20 test messages are written by hand, with sentence patterns that aren't in the training data.
3. A tag has an item, a color, a place, and a day. Each one comes from a short list, and different words can mean the same thing. For example, *navy* is `BLUE`.
4. The training program uses LoRA, and shows the training loss and the validation loss.
5. After training, it merges the adapter into the model and saves the result.
6. The evaluation program runs the test messages through the original model, the original model with instructions in the prompt, and the fine-tuned model. For each one it counts the valid tags, the parts that are right, and the tags that are completely right.

## Acceptance Criteria

- Every answer in the three data files is a valid tag.
- No message is in more than one data file.
- The fine-tuned model gets more tags completely right than the original model with instructions.
- The fine-tuned model runs in LM Studio after it's converted to GGUF.

## Out of Scope

- Messages about more than one item
- Items, colors, or places that aren't on the lists
