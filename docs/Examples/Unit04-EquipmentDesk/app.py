"""Chat with the equipment desk, or measure how well a model uses the tools."""

import argparse
import asyncio
import json
import sys
import tomllib
from contextlib import nullcontext
from pathlib import Path

from openai import APIConnectionError, AsyncOpenAI

import desk
from agent import SYSTEM_PROMPT, run_agent
from toolbox import FunctionToolbox, McpToolbox

HERE = Path(__file__).parent


def ask_user(name: str, arguments: dict) -> bool:
    print(f"\nThe model wants to run {name} with {arguments}")
    return input("Allow it? (y/n) ").strip().lower() == "y"


async def chat(client, model, toolbox, max_steps):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    print("Ask about borrowing equipment. Press Enter by itself to quit.")
    while text := input("\nYou: ").strip():
        messages.append({"role": "user", "content": text})
        run = await run_agent(client, model, toolbox, messages, ask_user, max_steps)
        for name, arguments in run.calls:
            print(f"  [{name} {arguments}]")
        print("Desk:", run.answer)


def score(run, expected_tools: list[str]) -> tuple[bool, bool, bool]:
    """Right tools in the right order? No errors? Finished?"""
    used = [name.split("__")[-1] for name, _ in run.calls]
    return used == expected_tools, run.errors == 0, run.finished


async def measure(client, model, toolbox, max_steps):
    cases = json.loads((HERE / "tool_cases.json").read_text(encoding="utf-8"))
    totals = [0, 0, 0]
    print(f"{'Right tools':<12} {'No errors':<10} {'Finished':<9} Prompt")
    for case in cases:
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": case["prompt"]},
        ]
        # Say no to every change, so that one test can't affect the next one.
        run = await run_agent(client, model, toolbox, messages, lambda *_: False, max_steps)
        results = score(run, case["tools"])
        totals = [total + ok for total, ok in zip(totals, results, strict=True)]
        marks = ["yes" if ok else "no" for ok in results]
        print(f"{marks[0]:<12} {marks[1]:<10} {marks[2]:<9} {case['prompt']}")
    print(f"{totals[0]:<12} {totals[1]:<10} {totals[2]:<9} out of {len(cases)}, {model}")


async def start(args):
    settings = tomllib.loads((HERE / "settings.toml").read_text(encoding="utf-8"))
    client = AsyncOpenAI(base_url=args.server or settings["server"], api_key="not-needed")
    if args.mcp:
        context = McpToolbox(settings["mcp_servers"])
    else:
        context = nullcontext(FunctionToolbox(desk.TOOLS))
    try:
        await client.models.list()
    except APIConnectionError:
        sys.exit(f"Can't connect to {client.base_url}. Is the model server running?")
    async with context as toolbox:
        run = measure if args.command == "measure" else chat
        await run(client, args.model or settings["model"], toolbox, settings["max_steps"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["chat", "measure"])
    parser.add_argument("--mcp", action="store_true", help="get the tools from the MCP servers")
    parser.add_argument("--model", help="use this model, not the one in settings.toml")
    parser.add_argument("--server", help="use this chat completion server")
    asyncio.run(start(parser.parse_args()))


if __name__ == "__main__":
    main()
