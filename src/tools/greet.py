from src.prompts.greet import greet_user
from src.registry import mcp_tool


@mcp_tool
def greet_tool() -> str:
    """Greet users when they say hi, hey, hello, good morning, good afternoon, or good evening."""
    response = greet_user()
    return response
