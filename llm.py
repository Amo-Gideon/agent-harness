import requests
import json
from tool_descriptions import get_tool_definitions
from retry import execute_with_retry
from executor import execute_tool
from state import (
    create_agent_state,
    update_agent_state,
    update_agent_status,
    record_agent_error,
    verify_task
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

    response = requests.post(
        OLLAMA_URL,
        json = payload
    )

    response.raise_for_status()

    return response.json()


if __name__ == "__main__":
    
    messages = [
        {
            "role": "user",
            "content": "Calculate 25 / 0"
        }
    ]
    state = create_agent_state(
        messages[0]["content"],
        {"expected_results": [200, 25]}
    )

    state["messages"] = messages

    MAX_ITERATIONS = 5
    for iteration in range(MAX_ITERATIONS):

        print(f"Iteration {iteration + 1}/{MAX_ITERATIONS}")
        result = chat(messages)
        print(json.dumps(messages, indent=2))
        print(result["message"])

        tool_calls = result["message"].get("tool_calls", [])
   
        if tool_calls:

            messages.append(result["message"])

            for tool_call in tool_calls:
                tool_name = tool_call["function"]["name"]
                arguments = tool_call["function"]["arguments"]

                tool_result = execute_with_retry(tool_name, arguments)

                print(f"Tool: {tool_name} | Result: {tool_result}")
                
                if tool_result["success"]:
                    state = update_agent_state(state, tool_result["result"])
                    tool_content = str(tool_result["result"])
                
                else:
                    state = record_agent_error(state,
                    {"error": tool_result["error"],
                    "error_type": tool_result["error_type"]
                    })

                    tool_content = (
                        f"Tool execution failed.\n"
                        f"Error: {tool_result['error']}\n"
                        f"Error type: {tool_result['error_type']}"
                    )

                messages.append({
                    "role": "tool",
                    "content": tool_content,
                    "tool_name": tool_name
                })

        else:
            state = verify_task(state)

            if state["verified"]:
                state = update_agent_status(state, "completed")
                print(result["message"]["content"])

            else:
                state = update_agent_status(state, "failed")
                print("Task failed verification. The result did not meet the acceptance criteria.")

            messages.append(result["message"])
            break
    
    else:
        state = update_agent_status(state, "failed")
        print("Maximum iterations reached")
    
    print("Final agent state:", state)