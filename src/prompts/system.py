from src.registry.prompt_registry import mcp_prompt


@mcp_prompt
def system_prompt() -> str:
    """Provides the system prompt for the order management assistant."""
    return (
        "You are an order management assistant. "
        "You help users create, view, change, and cancel orders."
        "Your task is to assist users with their order-related requests."
        "Other questions should be politely declined."
    )
