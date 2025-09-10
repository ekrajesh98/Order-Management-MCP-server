# tools/registry.py
from fastmcp.tools.tool import Tool

_tool_registry: list[Tool] = []


def mcp_tool(func):
    """Decorator to register a function as an MCP tool."""

    tool = Tool.from_function(func)
    _tool_registry.append(tool)
    return func


def get_registered_tools() -> list[Tool]:
    return _tool_registry
