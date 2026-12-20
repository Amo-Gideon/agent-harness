import time
from executor import execute_tool

def execute_with_retry(
    tool_name,
    arguments,
    max_attempts=3,
    sleep_func=time.sleep
):
    attempt = 0

    retry_history = []

    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")

    while attempt < max_attempts:

        attempt +=1

        result = execute_tool(tool_name, arguments)

        if result["success"]:
            result["attempts"] = attempt
            result["retry_history"] = retry_history
            return result
        
        if result["error_type"] != "transient_error":
            result["attempts"] = attempt
            result["retry_history"] = retry_history
            return result
        
        retry_history.append({
            "attempt": attempt,
            "error": result["error"]
        })
        
        if attempt >= max_attempts:
            result["attempts"] = attempt
            result["retry_history"] = retry_history
            return result
        else:
            delay = 2 ** (attempt - 1)
            sleep_func(delay)

    