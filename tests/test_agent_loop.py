import main
from tools import calculator
from retry import execute_with_retry as real_execute_with_retry
from errors import LLMConnectionError
def test_agent_loop_with_temporary_recovery(monkeypatch):


    monkeypatch.setattr(calculator, "recovery_attempts", 0)

    responses = [
        {
            "message": {
                "role": "assistant",
                "content": None,
                "tool_calls": [
                    {
                        "function": {
                            "name": "simulate_temporary_recovery",
                            "arguments": {}
                        }
                 }
                ]
            }
        },

        {
            "message": {
                "role": "assistant",
                "content": "The API call succeeded after retries."
            }
        }
    ]

    def fake_chat(messages, tools=None):
        return responses.pop(0)

    monkeypatch.setattr(main, "chat_with_retry", fake_chat)

    state = main.main()

    def fast_execute_with_retry(tool_name, arguments):
        return real_execute_with_retry(
            tool_name,
            arguments,
            sleep_func=lambda _: None
        )

    monkeypatch.setattr(main, "execute_with_retry", fast_execute_with_retry)

    assert state["status"] == "completed"
    assert state["verified"] is True
    assert state["tool_results"] == ["API response received"]
    assert calculator.recovery_attempts == 3



def test_agent_loop_with_permanent_failure(monkeypatch):
    monkeypatch.setattr(calculator, "recovery_attempts", 0)
    responses = [
        {
            "message": {
                "role": "assistant",
                "content": None,
                "tool_calls": [
                    {
                        "function": {
                            "name": "calculator",
                            "arguments": {
                                "a": 10,
                                "b": 5,
                                "operation": "power"
                            }
                        }
                    }
                ]
            }
        },
        {
            "message": {
                "role": "assistant",
                "content": "I could not complete the calculation because the operation is invalid."
            }
        }
    ]


    def fake_chat(messages , tools=None):
        return responses.pop(0)

    monkeypatch.setattr(main, "chat_with_retry", fake_chat)

    state = main.main()

    assert state["status"] == "failed"
    assert state["verified"] is False
    assert len(state["errors"]) == 1
    assert state["errors"][0]["error_type"] == "validation_error"


def test_agent_loop_with_llm_failure(monkeypatch):

    def fake_chat(messages, tools=None):
        raise LLMConnectionError("Could not connect to Ollama")

    monkeypatch.setattr(main, "chat_with_retry", fake_chat)

    state = main.main()

    assert state["status"] == "failed"
    assert len(state["errors"]) == 1
    assert state["errors"][0]["error_type"] == "llm_error"
    assert state["errors"][0]["error"] == "Could not connect to Ollama"
