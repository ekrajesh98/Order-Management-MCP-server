import requests
from fastmcp.server.dependencies import get_access_token

from src.config import settings
from src.registry import mcp_tool
from src.utils import get_headers, handle_response


@mcp_tool
def get_user_orders() -> list[dict]:
    """Get all orders for the authenticated user.
    Returns empty list if no orders found."""
    user_guid = get_access_token().claims.get("user_guid")
    response = requests.get(
        f"{settings.ORDERS_API.BASE_URL}/v1/orders", headers=get_headers(user_guid)
    )
    return handle_response(response)


@mcp_tool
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
        headers=get_headers(user_guid),
    )
    return handle_response(resp, expected_status_codes=[200, 201])


@mcp_tool
def get_order(order_unique_id: str) -> dict:
    """Fetch details of a specific order."""
    user_guid = get_access_token().claims.get("user_guid")
    if not user_guid:
        return {"error": "User GUID not found in token claims"}

    resp = requests.get(
        f"{settings.ORDERS_API.BASE_URL}/v1/orders/{order_unique_id}",
        headers=get_headers(user_guid),
    )
    return handle_response(resp, expected_status_codes=[200])


@mcp_tool
def cancel_order(order_unique_id: str) -> dict:
    """Cancels an existing order."""
    user_guid = get_access_token().claims.get("user_guid")
    if not user_guid:
        return {"error": "User GUID not found in token claims"}

    resp = requests.put(
        f"{settings.ORDERS_API.BASE_URL}/v1/orders/{order_unique_id}/cancel",
        headers=get_headers(user_guid),
    )
    return handle_response(resp)


@mcp_tool
def change_delivery_date(order_unique_id: str, new_date: str) -> dict:
    """Changes the delivery date for an order."""
    user_guid = get_access_token().claims.get("user_guid")
    if not user_guid:
        return {"error": "User GUID not found in token claims"}

    payload = {"delivery_date": new_date}
    resp = requests.put(
        f"{settings.ORDERS_API.BASE_URL}/v1/orders/{order_unique_id}/change-date",
        json=payload,
        headers=get_headers(user_guid),
    )
    return handle_response(resp)
