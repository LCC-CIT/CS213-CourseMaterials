# Requirements: Recipe Box

A worked example of changing an existing app with a coding agent. The app scales recipes and makes a shopping list. The project is one change to it, from the issue to the review, with the agent's setup included.

## Concepts It Illustrates

From [AI-Assisted and Agentic Coding](../../LectureNotes/CS213-Unit02-1-AgenticCoding.md) and [Managing a Coding Agent](../../LectureNotes/CS213-Unit02-2-ManagingCodingAgents.md):

- An instruction file for code that already exists
- Permissions, a hook, and a custom command
- Characterization tests, written before the change
- Issue, plan, change, and review, with tests in GitHub Actions

## How It Compares with Lab 2

| | **[Lab 2](../../Labs/Lab02-AgenticCoding/CS213-Lab02-AgenticCoding.md)** | **This example** |
| --- | --- | --- |
| App | Study Planner | Recipe Box |
| State | You fix an issue yourself | The issue is already fixed, so you can see each step |
| Evidence | A pull request on GitHub | Files in the `worklog` folder |

## Requirements for the Agent's Setup

1. `AGENTS.md` tells the agent how the code is organized, how to run the tests and linter, and the rules to follow.
2. The agent can run the tests and the linter without asking. It has to ask before it pushes, and it can't edit the characterization tests.
3. A hook runs the tests after every edit, and shows the agent any failure.
4. A custom command compares a branch with its issue, without changing any files.
5. A GitHub Actions workflow runs the linter and the tests on every pull request.

## Requirements for the Change

1. Teaspoons, tablespoons, and cups of the same ingredient are added together.
2. The total uses the largest unit that the recipes used, rounded to two decimal places.
3. If the recipes all use the same unit, the result is the same as before.
4. Weights and counted items stay on their own lines.

## Acceptance Criteria

- `Pancakes` and `Biscuits` together need `1.33 tbsp sugar`, not two lines of sugar.
- The characterization tests pass before the change and after it, without being edited.
- The change doesn't touch the data file or the command line.

## Out of Scope

- Converting between weight and volume
- Matching names that are almost the same, such as "egg" and "eggs"
