from executor import execute_tool


def test_unknown_tool():
    result = execute_tool("unknown_tool", {})

    assert result["success"] is False
    assert result["result"] is None
    assert result["error"] == "Tool not found"
    assert result["error_type"] == "tool_not_found"


def test_invalid_tool_arguments():
    result= execute_tool("calculator", {
        "a": "fifteen",
        "b": 12,
        "operation": "multiply"
    })

    assert result["success"] is False
    assert result["error_type"]  == "validation_error"


def test_invalid_tool_arguments():
    result= execute_tool("calculator", {
        "a": "fifteen",
        "b": 12,
        "operation": "multiply"
    })

    assert result["success"] is False
    assert result["error_type"]  == "validation_error"


def test_successful_tool_execution():
    result = execute_tool("calculator", {
        "a": 25,
        "b": 8,
        "operation": "multiply"
    })

    assert result["success"] is True
    assert result["result"] == 200
    assert result["error"] is None
    assert result["error_type"] is None

def test_tool_execution_error():
    result = execute_tool("calculator", {
        "a": 25,
        "b": 0,
        "operation": "divide"
    })

    assert result["success"] is False
    assert result["error_type"] == "execution_error"
    assert result["error"] == "Cannot divide by zero"


def test_transient_tool_error():
    result = execute_tool("simulate_api_failure", {})

    assert result["success"] is False
    assert result["error"] == "API temporarily unavailable"
    assert result["error_type"] == "transient_error"
