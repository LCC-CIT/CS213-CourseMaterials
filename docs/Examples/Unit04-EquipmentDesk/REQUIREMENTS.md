# Requirements: Equipment Desk

An assistant for a college equipment desk that lends out cameras, microphones, and projectors. A model answers questions and makes reservations by calling tools. The tools work two ways: as Python functions in the same program, and through MCP servers.

## Concepts It Illustrates

From [Function Calling](../../LectureNotes/CS213-Unit04-1-FunctionCalling.md) and [MCP and Local Models](../../LectureNotes/CS213-Unit04-2-McpAndLocalModels.md):

- Tool definitions made from type hints
- A tool-calling loop with parallel calls, several steps, a step limit, and errors sent back to the model
- Asking the user before a tool changes something
- An MCP server with tools, a resource, and a prompt, over Streamable HTTP
- A client that combines two servers
- Measuring how well a model uses tools

## How It Compares with Lab 4

| | **[Lab 4](../../Labs/Lab04-ToolUse/CS213-Lab04-ToolUse.md)** | **This example** |
| --- | --- | --- |
| Tools | Your own, or a course schedule lookup | Find, check, and reserve equipment |
| Second server | One you choose | A small calendar server over stdio |
| Changing data | Up to you | `reserve` needs the user's approval |
| Comparison | A local and a cloud model, with 15 prompts | Any models you choose, with 8 prompts |

## Functional Requirements

1. The user can ask which equipment there is, check whether an item is free for some dates, and reserve it.
2. Tool definitions are made from each function's type hints and docstring. They aren't written by hand.
3. The loop runs every tool call in a reply, and sends back one result for each.
4. The loop stops when the model answers without calling a tool, or after a number of steps set in `settings.toml`.
5. Arguments are validated before a tool runs. A made-up tool, arguments that aren't valid, and an error in a tool are all sent back to the model as messages, so that it can try again.
6. `reserve` runs only if the user approves that call.
7. The MCP server offers the same three tools, a `desk://policy` resource, and a `plan_a_shoot` prompt.
8. The client can combine the tools of several MCP servers. It adds the server's name to each tool's name, so that the names can't clash.
9. The `measure` command runs each test prompt. It records whether the model called the expected tools, whether there were errors, and whether it finished.

## Acceptance Criteria

- If the user says no, nothing is reserved.
- An item can't be reserved twice for the same day, or for more than 7 days.
- The assistant never says who has reserved an item.
- A model that keeps calling tools is stopped at the step limit.
- The tests run without a model.

## Out of Scope

- Saving reservations after the program ends
- Signing in, or checking student IDs
- Running the server on another computer, which would need authorization
