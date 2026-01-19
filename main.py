"""
Use the command: (fastmcp run main.py --host 0.0.0.0 --transport http --port 8000) to run the server.

"""

from fastmcp import FastMCP
import os
import random, json

mcp = FastMCP("Simple calculator Server")


@mcp.tool
def add_numbers(a, b) -> float:
    """Add two numbers together."""
    return a + b


@mcp.tool
def subtract_numbers(a, b) -> float:
    """Subtract two numbers."""
    return a - b


@mcp.tool
def random_number(start: int, stop: int) -> int:
    """Generate a random number."""
    return random.randint(start, stop)


@mcp.resource("info://server")
def server_info():
    return {
        "port": "8080",
        "transport": "http",
        "version": "1.0",
        "server_name": "Simple Calculator Server",
    }


if __name__ == "__main__":
    mcp.run(transport="http", port=8000, host="0.0.0.0")
