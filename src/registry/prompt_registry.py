from fastmcp.prompts import Prompt

_prompt_registry: list[Prompt] = []


def mcp_prompt(func):
    """Decorator to register a function as an MCP tool."""

    prompt = Prompt.from_function(func)
    _prompt_registry.append(prompt)
    return func


def get_registered_prompts() -> list[Prompt]:
    return _prompt_registry
