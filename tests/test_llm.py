import pytest
import requests
import llm
from errors import (
    LLMTimeoutError,
    LLMConnectionError,
    LLMServerError,
    LLMResponseError
)

def test_llm_timeout(monkeypatch):

    def fake_post(*args, **kwargs):
        raise requests.exceptions.Timeout

    monkeypatch.setattr(llm.requests, "post", fake_post)

    with pytest.raises(LLMTimeoutError):
        llm.chat([])


def test_llm_connection_error(monkeypatch):

    def fake_post(*args, **kwargs):
        raise requests.exceptions.ConnectionError

    monkeypatch.setattr(llm.requests, "post", fake_post)

    with pytest.raises(LLMConnectionError):
        llm.chat([])



def test_llm_server_error(monkeypatch):

    class FakeResponse:
        status_code = 503

        def raise_for_status(self):
            raise requests.exceptions.HTTPError

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(llm.requests, "post", fake_post)

    with pytest.raises(LLMServerError) as exc_info:
        llm.chat([])

    assert exc_info.value.status_code == 503


def test_llm_invalid_json(monkeypatch):

    class FakeResponse:

        def raise_for_status(self):
            pass

        def json(self):
            raise requests.exceptions.JSONDecodeError(
                "Invalid JSON",
                "invalid",
                0
            )

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(llm.requests, "post", fake_post)

    with pytest.raises(LLMResponseError):
        llm.chat([])


def test_llm_invalid_response_type(monkeypatch):

    class FakeResponse:

        def raise_for_status(self):
            pass

        def json(self):
            return ["invalid response"]

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(llm.requests, "post", fake_post)

    with pytest.raises(LLMResponseError):
        llm.chat([])

def test_llm_missing_message(monkeypatch):

    class FakeResponse:

        def raise_for_status(self):
            pass

        def json(self):
            return {
                        "model": "qwen2.5:7b",
                        "done": True
                    }

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(llm.requests, "post", fake_post)

    with pytest.raises(LLMResponseError):
        llm.chat([])


def test_llm_invalid_message_type(monkeypatch):

    class FakeResponse:

        def raise_for_status(self):
            pass

        def json(self):
            return {
                        "message": "Hello, I am Qwen"
                    }

    def fake_post(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(llm.requests, "post", fake_post)

    with pytest.raises(LLMResponseError):
        llm.chat([])
