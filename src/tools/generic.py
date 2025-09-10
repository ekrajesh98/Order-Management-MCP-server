from datetime import date

from ..registry import mcp_tool


@mcp_tool
def get_current_date() -> date:
    """Returns the current date in YYYY-MM-DD format"""
    return date.today()
