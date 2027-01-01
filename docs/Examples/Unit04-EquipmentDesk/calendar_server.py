"""A small second MCP server, over stdio, so that the client has two servers to combine."""

from datetime import date, timedelta

from mcp.server import MCPServer

server = MCPServer("Calendar")


@server.tool()
def weekday(day: date) -> str:
    """Get the day of the week for a date."""
    return f"{day:%A}"


@server.tool()
def add_days(day: date, days: int) -> str:
    """Get the date that is some number of days after a date."""
    return str(day + timedelta(days=days))


if __name__ == "__main__":
    server.run()
