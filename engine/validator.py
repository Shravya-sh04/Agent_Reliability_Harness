
def validate_arguments(tool_name: str, arguments: dict) -> dict:
    """Check whether tool arguments contain the required fields."""

    required_fields = {
        "get_ticket_status": ["ticket_id"],
        "search_faq": ["query"],
        "create_support_ticket": ["category", "description"]
    }

    if tool_name not in required_fields:
        return {
            "valid": False,
            "reason": "Unknown tool"
        }

    missing = [
        field for field in required_fields[tool_name]
        if field not in arguments
    ]

    if missing:
        return {
            "valid": False,
            "reason": f"Missing required fields: {missing}"
        }

    return {
        "valid": True,
        "reason": "Arguments are valid"
    }
