from datetime import datetime
from zoneinfo import ZoneInfo

import requests
from fastmcp import FastMCP

mcp = FastMCP(name="order-mcp", version="1.0.0", stateless_http=True)

ORDER_API_BASE = (
    "http://0.0.0.0:8500/api/v1"  # Update to docker service name in compose
)


def _headers(user_guid: str):
    """Helper to return headers with user GUID."""
    return {"user-guid": user_guid}


def _handle_response(resp, expected_status_codes=[200]):
    """Helper to handle API responses consistently."""
    if resp.status_code in expected_status_codes:
        response = resp.json()
        print(f"=======response: {response} =======")
        return response
    else:
        return {"error": resp.text, "status_code": resp.status_code}


@mcp.prompt(name="system", description="Define assistant role and behavior")
def system_prompt():
    return (
        "You are an order management assistant. "
        "You help users create, view, change, and cancel orders."
    )


# ---- PROMPTS ----
@mcp.prompt(name="greet-user", description="Greet a chatbot user with their name")
def greet_user_prompt(name: str):
    return "Hello! How can I help you with your order today?"


# ---- RESOURCES ----
@mcp.tool()
def get_user_orders_resource(user_guid: str):
    """Get all orders for the user - renamed to avoid confusion with get_order tool."""
    resp = requests.get(f"{ORDER_API_BASE}/orders", headers=_headers(user_guid))
    print(f"=======response: {resp} =======")
    return _handle_response(resp)


# ---- TOOLS ----
@mcp.tool()
def create_order(product_name: str, delivery_date: str, user_guid: str):
    """Creates a new order in the system."""
    payload = {
        "product_name": product_name,
        "delivery_date": delivery_date,
    }
    resp = requests.post(
        f"{ORDER_API_BASE}/orders",
        json=payload,
        headers=_headers(user_guid),
    )
    # POST requests typically return 201 for successful creation
    return _handle_response(resp, expected_status_codes=[200, 201])


@mcp.tool()
def get_order(order_unique_id: str, user_guid: str):
    """Fetch details of a specific order."""
    resp = requests.get(
        f"{ORDER_API_BASE}/orders/{order_unique_id}",
        headers=_headers(user_guid),
    )
    # Handle both success (200) and not found (404) appropriately
    return _handle_response(resp, expected_status_codes=[200])


@mcp.tool()
def get_all_orders(user_guid: str):
    """Get all orders for the user."""
    resp = requests.get(
        f"{ORDER_API_BASE}/orders",
        headers=_headers(user_guid),
    )
    return _handle_response(resp)


@mcp.tool()
def cancel_order(order_unique_id: str, user_guid: str):
    """Cancels an existing order."""
    resp = requests.put(
        f"{ORDER_API_BASE}/orders/{order_unique_id}/cancel",
        headers=_headers(user_guid),
    )
    return _handle_response(resp)


@mcp.tool()
def change_delivery_date(order_unique_id: str, new_date: str, user_guid: str):
    """Changes the delivery date for an order."""
    payload = {"delivery_date": new_date}
    resp = requests.put(
        f"{ORDER_API_BASE}/orders/{order_unique_id}/change-date",
        json=payload,
        headers=_headers(user_guid),
    )
    return _handle_response(resp)


@mcp.tool()
def get_current_datetime():
    """Returns the current date and time in UTC timezone"""
    return datetime.now(tz=ZoneInfo("UTC"))


if __name__ == "__main__":
    mcp.run(transport="http")
