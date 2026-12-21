import pytest
import llm_retry

from errors import (
    LLMTimeoutError,
    LLMConnectionError,
    LLMServerError,
    LLMResponseError
)



def test_retry_after_connection_error(monkeypatch):
    attempts = []


    def fake_chat(messages, tools=None):
        attempts.append(1)

        if len(attempts) == 1:
            raise LLMConnectionError("Could not connect to Ollama")

        return {"message": {"content": "API response received"}}

    monkeypatch.setattr(llm_retry, "chat", fake_chat)
    delays = []

    def fake_sleep(seconds):
        delays.append(seconds)


    result = llm_retry.chat_with_retry(
        messages = [],
        max_attempts = 3,
        sleep_func = fake_sleep
    )

    assert result["message"]["content"] == "API response received"
    assert len(attempts) == 2
    assert delays == [1]



def test_retry_after_timeout(monkeypatch):

    attempts = []

    def fake_chat(messages, tools=None):
        attempts.append(1)

        if len(attempts) == 1:
            raise LLMTimeoutError
        else:
            return {"message": {"content": "Successful"}}

    monkeypatch.setattr(llm_retry, "chat", fake_chat)

    delays = []

    def fake_sleep(seconds):
        delays.append(seconds)


    result = llm_retry.chat_with_retry(
        messages = [],
        max_attempts = 3,
        sleep_func = fake_sleep
    )

    assert result["message"]["content"] == "Successful"
    assert len(attempts) == 2
    assert delays == [1]


def test_retry_after_server_error(monkeypatch):

    attempts = []

    def fake_chat(messages, tools=None):
        attempts.append(1)

        if len(attempts) == 1:
            raise LLMServerError("Ollama server unavailable",status_code=503)

        else:
            return {"message": {"content": "Successful"}}

    monkeypatch.setattr(llm_retry, "chat", fake_chat)

    delays = []

    def fake_sleep(seconds):
        delays.append(seconds)


    result = llm_retry.chat_with_retry(
        messages = [],
        max_attempts = 3,
        sleep_func = fake_sleep
    )

    assert result["message"]["content"] == "Successful"
    assert len(attempts) == 2
    assert delays == [1]


def test_no_retry_after_unauthorized(monkeypatch):

    attempts = []

    def fake_chat(messages, tools=None):
        attempts.append(1)

        if len(attempts) == 1:
            raise LLMServerError(
                "Ollama unauthorized",
                status_code=401
            )

        else:
            return {"message": {"content": "Successful"}}

    monkeypatch.setattr(llm_retry, "chat", fake_chat)


    delays = []

    def fake_sleep(seconds):

        delays.append(seconds)

    with pytest.raises(LLMServerError) as exc_info:
        llm_retry.chat_with_retry(
            messages = [],
            max_attempts = 3,
            sleep_func = fake_sleep
        )

    assert exc_info.value.status_code == 401
    assert len(attempts) == 1
    assert delays == []

def test_retry_exhausted(monkeypatch):

    attempts = []

    def fake_chat(messages, tools=None):
        attempts.append(1)

        raise LLMConnectionError("Could not connect to Ollama")

    monkeypatch.setattr(llm_retry, "chat", fake_chat)

    delays = []

    def fake_sleep(seconds):
        delays.append(seconds)


    with pytest.raises(LLMConnectionError):
        llm_retry.chat_with_retry(
            messages=[],
            max_attempts=3,
            sleep_func=fake_sleep
        )

    assert len(attempts) == 3
    assert delays == [1, 2]


def test_invalid_max_attempts():

    with pytest.raises(ValueError):
        llm_retry.chat_with_retry(
            messages = [],
            max_attempts=0
        )


def test_no_retry_after_invalid_response(monkeypatch):
    attempts = []
    def fake_chat(messages, tools=None):

        attempts.append(1)

        raise LLMResponseError("LLM error response")

    monkeypatch.setattr(llm_retry, "chat", fake_chat)

    with pytest.raises(LLMResponseError):
        llm_retry.chat_with_retry(
            messages = [],
            max_attempts=3
        )

    assert len(attempts) == 1
