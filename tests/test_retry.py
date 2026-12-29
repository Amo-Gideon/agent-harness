import retry
import pytest

def test_retry_succeeds_after_temporary_failures(monkeypatch):

    responses = [
        {
            "success": False,
            "result": None,
            "error": "API temporarily unavailable",
            "error_type": "transient_error"
        },
        {
            "success": False,
            "result": None,
            "error": "API temporarily unavailable",
            "error_type": "transient_error"
        },
        {
            "success": True,
            "result": "API response received",
            "error": None,
            "error_type": None
        }
    ]

    def fake_execute_tool(tool_name, arguments):
        return responses.pop(0)

    monkeypatch.setattr(retry, "execute_tool", fake_execute_tool)

    sleep_delays = []

    def fake_sleep(delay):
        sleep_delays.append(delay)

    result = retry.execute_with_retry(
        "test_tool",
        {},
        max_attempts=3,
        sleep_func=fake_sleep
    )

    assert result["success"] is True
    assert result["attempts"] == 3
    assert len(result["retry_history"]) == 2
    assert sleep_delays == [1, 2]


def test_permanent_error_does_not_retry(monkeypatch):

    def fake_execute_tool(tool_name, arguments):
        return {
            "success": False,
            "result": None,
            "error": "Cannot divide by zero",
            "error_type": "execution_error"
        }

    monkeypatch.setattr(retry, "execute_tool", fake_execute_tool)
    sleep_delays = []

    def fake_sleep(delay):
        sleep_delays.append(delay)


    result = retry.execute_with_retry(
        "calculator",
        {},
        max_attempts=3,
        sleep_func=fake_sleep
    )

    assert result["success"] is False
    assert result["attempts"] == 1
    assert result["retry_history"] == []
    assert sleep_delays == []


def test_retry_exhausted(monkeypatch):
    def fake_execute_tool(tool_name, arguments):
        return {
            "success": False,
            "result": None,
            "error": "API temporarily unavailable",
            "error_type": "transient_error"
        }

    monkeypatch.setattr(retry, "execute_tool", fake_execute_tool)

    sleep_delays = []

    def fake_sleep(delay):
        sleep_delays.append(delay)

    result = retry.execute_with_retry(
        "test_tool",
        {},
        max_attempts=3,
        sleep_func=fake_sleep
    )

    assert result["success"] is False
    assert result["attempts"] == 3
    assert len(result["retry_history"]) == 3
    assert sleep_delays == [1,2]


def test_invalid_max_attempts():
    with pytest.raises(ValueError, match="max_attempts must be at least 1"):
        retry.execute_with_retry(
            "test_tool",
            {},
            max_attempts=0
        )

def test_real_tool_failure_exhausts_retries():
    sleep_delays = []

    def fake_sleep(delay):
        sleep_delays.append(delay)

    result = retry.execute_with_retry(
        "simulate_api_failure",
        {},
        max_attempts=3,
        sleep_func=fake_sleep
    )

    assert result["success"] is False
    assert result["error"] == "API temporarily unavailable"
    assert result["error_type"] == "transient_error"
    assert result["attempts"] == 3
    assert len(result["retry_history"]) == 3
    assert sleep_delays == [1, 2]