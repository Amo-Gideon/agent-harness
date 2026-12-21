import time
from llm import chat
from errors import(
    LLMTimeoutError,
    LLMConnectionError,
    LLMServerError)

RETRYABLE_STATUS_CODES = {500, 502, 503, 504}

def chat_with_retry(messages, tools=None, max_attempts=3, sleep_func=time.sleep):
    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")

    attempt = 0

    while attempt < max_attempts:
        attempt += 1

        try:
            result = chat(messages, tools)
            return result

        except(LLMTimeoutError, LLMConnectionError):
            if attempt >= max_attempts:
                raise

            delay = 2 ** (attempt - 1)
            sleep_func(delay)


        except LLMServerError as error:

            if error.status_code not in RETRYABLE_STATUS_CODES:
                raise

            if attempt >= max_attempts:
                raise

            delay = 2 ** (attempt - 1)
            sleep_func(delay)
