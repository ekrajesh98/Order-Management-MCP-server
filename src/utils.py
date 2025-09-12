def handle_response(resp, expected_status_codes=[200]):
    """Helper to handle API responses consistently."""
    if resp.status_code in expected_status_codes:
        response = resp.json()
        return response
    else:
        return {"error": resp.text, "status_code": resp.status_code}


def get_headers(user_guid: str):
    """Helper to return headers with user GUID."""
    return {"user-guid": user_guid}
