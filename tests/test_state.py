from state import create_agent_state, update_agent_state, record_agent_error, verify_task, update_agent_status, record_tool_execution
import pytest

def test_create_agent_state():

    state = create_agent_state(
        "Calculate 25 * 8",
        {"expected_results": [200]}
    )

    assert state["task"] == "Calculate 25 * 8"
    assert state["status"] == "running"
    assert state["verified"] is False
    assert state["iteration"] == 0
    assert state["tool_results"] == []
    assert state["messages"] == []
    assert state["errors"] == []
    assert state["acceptance_criteria"] == {
        "expected_results": [200]
    }

def test_update_agent_state():
    state = create_agent_state("Calculate 25 * 8")

    state = update_agent_state(state, 200)

    assert state["iteration"] == 1
    assert state["tool_results"] == [200]

def test_record_agent_error():
    state = create_agent_state("Calculate 25 / 0")

    error = {
        "error": "Cannot divide by zero",
        "error_type": "execution_error"
    }

    state = record_agent_error(state, error)

    assert state["iteration"] == 1
    assert state["errors"] == [error]

def test_verify_task_success():
    state = create_agent_state(
        "Calculate 25 * 8",
        {"expected_results": [200]}
    )

    state = update_agent_state(state, 200)
    state = verify_task(state)

    assert state["verified"] is True

def test_verify_task_failure():
    state = create_agent_state(
        "Calculate 25 * 8",
        {"expected_results": [200]}
    )

    state = update_agent_state(state, 150)
    state = verify_task(state)

    assert state["verified"] is False

def test_completed_status_requires_verification():
    state = create_agent_state("Calculate 25 * 8")

    state = update_agent_status(state, "completed")

    assert state["status"] == "running"

def test_completed_status_after_verification():
    state = create_agent_state(
        "Calculate 25 * 8",
        {"expected_results": [200]}
    )

    state = update_agent_state(state, 200)
    state = verify_task(state)
    state = update_agent_status(state, "completed")

    assert state["verified"] is True
    assert state["status"] == "completed"

def test_task_with_errors_fails_verification():
    state = create_agent_state(
        "Calculate 25 * 8",
        {"expected_results": [200]}
    )

    state = update_agent_state(state, 200)

    state = record_agent_error(state, {
        "error": "Unexpected failure",
        "error_type": "execution_error"
    })

    state = verify_task(state)

    assert state["verified"] is False

def test_verify_task_without_acceptance_criteria():
    state = create_agent_state("Calculate 25 * 8")

    state = verify_task(state)

    assert state["verified"] is False

def test_invalid_agent_status():
    state = create_agent_state("Calculate 25 * 8")

    with pytest.raises(ValueError):
        update_agent_status(state, "banana")

def test_record_tool_execution_success():

    tool_result ={
        "success": True,
        "attempts": 1,
        "retry_history": []
    }
    state = create_agent_state("calculate 25 * 8")

    state = record_tool_execution(state, "calculator", tool_result)

    assert state["metrics"]["tool_calls"] == 1
    assert state["metrics"]["successful_tool_calls"] == 1
    assert state["metrics"]["failed_tool_calls"] == 0
    assert state["metrics"]["retries"] == 0


def test_record_tool_execution_failure():
    state = create_agent_state("calculate 25 * 8")

    tool_result = {
        "success": False,
        "attempts": 3,
        "retry_history": [
            {"attempt": 1, "error": "Temporary failure"},
            {"attempt": 2, "error": "Temporary failure"}
        ],
        "error": "Maximum attempts reached",
        "error_type": "transient_error"
    }

    state = record_tool_execution(state, "calculator", tool_result)

    assert state["metrics"]["tool_calls"] == 1
    assert state["metrics"]["successful_tool_calls"] == 0
    assert state["metrics"]["failed_tool_calls"] == 1
    assert state["metrics"]["retries"] == 2
