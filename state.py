VALID_STATUSES = {"running", "completed", "failed"}

def create_agent_state(task, acceptance_criteria=None):

    state = {
        "task": task,
        "status": "running",
        "verified": False,
        "iteration": 0,
        "tool_results": [],
        "messages": [],
        "errors": [],
        "acceptance_criteria": acceptance_criteria or {}
    }

    return state

def update_agent_state(state, tool_result):
    state["iteration"] += 1
    state["tool_results"].append(tool_result)

    return state

def update_agent_status(state, status):
    if status not in VALID_STATUSES:
        raise ValueError("Invalid agent status")

    if status in VALID_STATUSES:
        if status == "completed":
            if state["verified"] == True:
                state["status"] = status

    else:
        state["status"] = status
    return state

def record_agent_error(state, error):
    state["iteration"] += 1
    state["errors"].append(error)

    return state

def verify_task(state):
    expected_results = state["acceptance_criteria"].get("expected_results")

    actual_results = state["tool_results"]

    if expected_results == actual_results and state["errors"] == []:
        state["verified"] = True
    
    else:
        state["verified"] = False

    return state


if __name__ == "__main__":
    state = create_agent_state(
        "Calculate 25 * 8 and 100 / 4",
        {"expected_results": [200, 25]}
    )

    state = update_agent_state(state, 200)
    state = update_agent_state(state, 25)

    state = verify_task(state)

    print("Multiple results verified:", state["verified"])