"""The tool-calling loop."""

import json
from dataclasses import dataclass, field

from toolbox import ToolError

SYSTEM_PROMPT = (
    "You help students borrow equipment. Use the tools to look things up; never guess an item ID, "
    "a date, or whether something is available. Loans start in 2027."
)

# Tools that change something. The user has to approve each call.
NEEDS_APPROVAL = {"reserve"}


@dataclass
class Run:
    """What happened while the agent worked on one request."""

    answer: str = ""
    calls: list[tuple[str, str]] = field(default_factory=list)  # (tool, arguments as JSON)
    errors: int = 0
    finished: bool = False


def needs_approval(tool_name: str) -> bool:
    return tool_name.split("__")[-1] in NEEDS_APPROVAL


async def run_tool(toolbox, call, approve) -> tuple[str, bool]:
    """Run one tool call. Returns the text for the model, and whether it worked."""
    name = call.function.name
    try:
        arguments = json.loads(call.function.arguments or "{}")
        if needs_approval(name) and not approve(name, arguments):
            return "The user said no. Ask what they'd like to change.", True
        return await toolbox.call(name, arguments), True
    except json.JSONDecodeError as error:
        return f"Error: the arguments weren't valid JSON. {error}", False
    except ToolError as error:
        return f"Error: {error}", False


async def run_agent(client, model, toolbox, messages, approve, max_steps=6) -> Run:
    """Send, run the tools the model asks for, send the results, and repeat."""
    run = Run()
    for _ in range(max_steps):
        response = await client.chat.completions.create(
            model=model,
            messages=messages,
            tools=toolbox.definitions,
            temperature=0,
            reasoning_effort="none",
        )
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        if not message.tool_calls:  # No tools wanted, so this is the final answer.
            run.answer = message.content or ""
            run.finished = True
            return run
        for call in message.tool_calls:  # There can be several in one reply.
            run.calls.append((call.function.name, call.function.arguments))
            text, worked = await run_tool(toolbox, call, approve)
            run.errors += not worked
            # Every call needs a result with the same ID, even if it failed.
            messages.append({"role": "tool", "tool_call_id": call.id, "content": text})
    run.answer = f"Stopped after {max_steps} steps without an answer."
    return run
