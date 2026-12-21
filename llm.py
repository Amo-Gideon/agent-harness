import requests
from tool_descriptions import get_tool_definitions
from errors import (
    LLMTimeoutError,
    LLMConnectionError,
    LLMServerError,
    LLMResponseError
)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:7b"

def chat(messages, tools=None):
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False
    }

    if tools is None:
        tools = get_tool_definitions()

    payload["tools"] = tools

    try:
        response = requests.post(
            OLLAMA_URL,
            json = payload,
            timeout = 30
        )

    except requests.exceptions.Timeout:
        raise LLMTimeoutError("Ollama request timed out")

    except requests.exceptions.ConnectionError:
        raise LLMConnectionError("Could not connect to Ollama")

    try:
        response.raise_for_status()

    except requests.exceptions.HTTPError:
        raise LLMServerError(
            "Ollama returned an unsuccessful HTTP response",
            status_code=response.status_code
        )

    try:
        result = response.json()

    except requests.exceptions.JSONDecodeError:
        raise LLMResponseError("Ollama returned invalid JSON")

    if not isinstance(result, dict):
        raise LLMResponseError("Invalid Ollama response structure")

    if "message" not in result:
        raise LLMResponseError("Invalid Ollama response structure")

    if not isinstance(result["message"], dict):
        raise LLMResponseError("Invalid Ollama response structure")

    return result
