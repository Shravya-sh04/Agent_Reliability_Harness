
def evaluate_test_case(
    expected_tool,
    expected_arguments,
    actual_tool,
    actual_arguments,
    validation_result
):
    """Evaluate the AI agent's tool call."""

    tool_correct = expected_tool == actual_tool

    arguments_correct = (
        expected_arguments == actual_arguments
    )

    schema_valid = (
        validation_result.get("valid", False)
        if actual_tool else True
    )

    passed = (
        tool_correct
        and arguments_correct
        and schema_valid
    )

    return {
        "tool_correct": tool_correct,
        "arguments_correct": arguments_correct,
        "schema_valid": schema_valid,
        "passed": passed
    }
