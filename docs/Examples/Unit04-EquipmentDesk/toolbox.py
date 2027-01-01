"""Two kinds of toolbox for the agent: plain Python functions, and MCP servers.

Both have a list of tool definitions, and a call() method that runs a tool and returns text.
"""

import inspect
import json
import sys
from contextlib import AsyncExitStack
from pathlib import Path
from typing import get_type_hints

from mcp import Client, StdioServerParameters
from pydantic import create_model
from pydantic_core import to_jsonable_python


class ToolError(Exception):
    """A problem to send back to the model, so that it can try again."""


def definition(name: str, description: str, parameters: dict) -> dict:
    """A tool definition in the format that the chat completion API uses."""
    function = {"name": name, "description": description, "parameters": parameters}
    return {"type": "function", "function": function}


class FunctionToolbox:
    """Makes tools from Python functions, using their type hints and docstrings."""

    def __init__(self, functions):
        self.functions = {f.__name__: f for f in functions}
        self.models = {name: self._arguments_model(f) for name, f in self.functions.items()}
        self.definitions = [
            definition(name, inspect.getdoc(f), self.models[name].model_json_schema())
            for name, f in self.functions.items()
        ]

    @staticmethod
    def _arguments_model(function):
        """A Pydantic model with one field for each of the function's parameters."""
        hints = get_type_hints(function, include_extras=True)
        fields = {}
        for name, parameter in inspect.signature(function).parameters.items():
            required = parameter.default is inspect.Parameter.empty
            fields[name] = (hints[name], ... if required else parameter.default)
        return create_model(function.__name__, **fields)

    async def call(self, name: str, arguments: dict) -> str:
        if name not in self.functions:
            raise ToolError(f"There's no tool named {name}. Use one of {list(self.functions)}.")
        try:
            # Validate before running. This also turns "2027-02-01" into a date.
            checked = self.models[name].model_validate(arguments)
            values = {field: getattr(checked, field) for field in type(checked).model_fields}
            result = self.functions[name](**values)
        except ValueError as error:  # Pydantic's ValidationError is a ValueError too.
            raise ToolError(str(error)) from error
        return json.dumps(to_jsonable_python(result))


class McpToolbox:
    """Combines the tools from several MCP servers.

    Each tool's name starts with its server's name, so two servers can have tools
    with the same name.
    """

    def __init__(self, servers: dict):
        self.servers = servers
        self.clients = {}
        self.definitions = []
        self._open = AsyncExitStack()

    async def __aenter__(self):
        for server_name, where in self.servers.items():
            if isinstance(where, str) and where.endswith(".py"):  # Start it, and use stdio.
                script = str(Path(__file__).parent / where)
                where = StdioServerParameters(command=sys.executable, args=[script])
            client = await self._open.enter_async_context(Client(where))
            self.clients[server_name] = client
            for tool in (await client.list_tools()).tools:
                name = f"{server_name}__{tool.name}"
                self.definitions.append(definition(name, tool.description, tool.input_schema))
        return self

    async def __aexit__(self, *error):
        await self._open.aclose()

    async def call(self, name: str, arguments: dict) -> str:
        if name not in [d["function"]["name"] for d in self.definitions]:
            raise ToolError(f"There's no tool named {name}.")
        server_name, tool_name = name.split("__", 1)
        result = await self.clients[server_name].call_tool(tool_name, arguments)
        text = "\n".join(part.text for part in result.content if part.type == "text")
        if result.is_error:
            raise ToolError(text)
        return text
