import requests
from fastmcp import FastMCP
from fastmcp.server.auth.providers.jwt import JWTVerifier
from fastmcp.server.context import Context
from fastmcp.server.dependencies import get_access_token

import src.tools  # noqa: F401
from src.config import settings
from src.registry import get_registered_tools

# Create JWT verifier for authentication
auth_provider = JWTVerifier(
    public_key=settings.AUTH.PUBLIC_KEY,
    algorithm=settings.AUTH.ENCRYPTION_ALGORITHM,
)

# Initialize FastMCP with authentication
mcp = FastMCP(name="orders-mcp", version="1.0.0", auth=auth_provider)

for tool in get_registered_tools():
    mcp.add_tool(tool)


def _handle_response(resp, expected_status_codes=[200]):
    """Helper to handle API responses consistently."""
    if resp.status_code in expected_status_codes:
        response = resp.json()
        return response
    else:
        return {"error": resp.text, "status_code": resp.status_code}


def _headers(user_guid: str):
    """Helper to return headers with user GUID."""
    return {"user-guid": user_guid}


@mcp.prompt(name="system", description="Define assistant role and behavior")
def system_prompt(ctx: Context):
    return (
        "You are an order management assistant. "
        "You help users create, view, change, and cancel orders."
    )


@mcp.prompt(name="greet-user", description="Greet a chatbot user with their name")
def greet_user_prompt(ctx: Context):
    # Access user info from JWT claims
    user_email = ctx.auth_claims.get("email", "User")
    return f"Hello {user_email}! How can I help you with your order today?"


@mcp.tool()
def get_user_orders() -> list[dict]:
    """Get all orders for the authenticated user.
    Returns empty list if no orders found."""
    user_guid = get_access_token().claims.get("user_guid")
    response = requests.get(
        f"{settings.ORDERS_API.BASE_URL}/v1/orders", headers=_headers(user_guid)
    )
    return _handle_response(response)


@mcp.tool()
def create_order(product_name: str, delivery_date: str) -> dict:
    """Creates a new order in the system."""
    user_guid = get_access_token().claims.get("user_guid")
    if not user_guid:
        return {"error": "User GUID not found in token claims"}

    payload = {
        "product_name": product_name,
        "delivery_date": delivery_date,
    }
    resp = requests.post(
        f"{settings.ORDERS_API.BASE_URL}/v1/orders",
        json=payload,
        headers=_headers(user_guid),
    )
    return _handle_response(resp, expected_status_codes=[200, 201])


@mcp.tool()
def get_order(order_unique_id: str) -> dict:
    """Fetch details of a specific order."""
    user_guid = get_access_token().claims.get("user_guid")
    if not user_guid:
        return {"error": "User GUID not found in token claims"}

    resp = requests.get(
        f"{settings.ORDERS_API.BASE_URL}/v1/orders/{order_unique_id}",
        headers=_headers(user_guid),
    )
    return _handle_response(resp, expected_status_codes=[200])


@mcp.tool()
def cancel_order(order_unique_id: str) -> dict:
    """Cancels an existing order."""
    user_guid = get_access_token().claims.get("user_guid")
    if not user_guid:
        return {"error": "User GUID not found in token claims"}

    resp = requests.put(
        f"{settings.ORDERS_API.BASE_URL}/v1/orders/{order_unique_id}/cancel",
        headers=_headers(user_guid),
    )
    return _handle_response(resp)


@mcp.tool()
def change_delivery_date(order_unique_id: str, new_date: str) -> dict:
    """Changes the delivery date for an order."""
    user_guid = get_access_token().claims.get("user_guid")
    if not user_guid:
        return {"error": "User GUID not found in token claims"}

    payload = {"delivery_date": new_date}
    resp = requests.put(
        f"{settings.ORDERS_API.BASE_URL}/v1/orders/{order_unique_id}/change-date",
        json=payload,
        headers=_headers(user_guid),
    )
    return _handle_response(resp)


# @mcp.tool()
# def get_current_datetime() -> datetime:
#     """Returns the current date and time in UTC timezone"""
#     return datetime.now(tz=ZoneInfo("UTC"))


# @mcp.resource("datetime://current")
# def get_current_time() -> str:
#     """Get the current date and time"""
#     return datetime.now().isoformat()
