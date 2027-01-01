"""An MCP server for the equipment desk, over Streamable HTTP.

It has tools (for the model), a resource (data to read), and a prompt (a template for the user).
"""

from functools import wraps

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

import desk

server = MCPServer("Equipment Desk")


def report_errors(function):
    """Send a ValueError's message to the model, so that it can fix its mistake."""
    @wraps(function)
    def wrapper(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except ValueError as error:
            raise ToolError(str(error)) from error

    return wrapper


for tool in desk.TOOLS:
    server.tool()(report_errors(tool))


@server.resource("desk://policy")
def policy() -> str:
    """The rules for borrowing equipment."""
    return desk.POLICY


@server.prompt()
def plan_a_shoot(project: str) -> str:
    """Plan what to borrow for a video project."""
    return (
        f"I'm making a video: {project}. Look at the equipment you have, suggest what I should "
        "borrow, and say why. Don't reserve anything yet."
    )


if __name__ == "__main__":
    # 127.0.0.1 means that only programs on this computer can connect.
    server.run("streamable-http", host="127.0.0.1", port=8000)
