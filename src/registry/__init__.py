from .prompt_registry import get_registered_prompts, mcp_prompt
from .resource_registry import get_registered_resources, mcp_resource
from .tool_registry import get_registered_tools, mcp_tool

__all__ = [
    "get_registered_tools",
    "mcp_tool",
    "get_registered_prompts",
    "mcp_prompt",
    "get_registered_resources",
    "mcp_resource",
]
