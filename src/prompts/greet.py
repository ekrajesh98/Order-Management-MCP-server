from src.registry.prompt_registry import mcp_prompt


@mcp_prompt
def greet_user() -> str:
    """
    Greet a chatbot user with a friendly message.
    Returns a greeting string.
    """
    return """Hello, I hope you are having a great day!. How can I assist you with your orders today?"""
