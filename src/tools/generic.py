from datetime import date, datetime
from zoneinfo import ZoneInfo

from ..registry import mcp_tool


@mcp_tool
def get_current_date() -> date:
    """Returns the current date in YYYY-MM-DD format"""
    return date.today()


@mcp_tool
def get_current_datetime() -> datetime:
    """Returns the current date and time in UTC timezone"""
    return datetime.now(tz=ZoneInfo("UTC"))


@mcp_tool
def get_current_time() -> str:
    """Get the current date and time"""
    return datetime.now().isoformat()
