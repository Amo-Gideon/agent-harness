from tools.calculator import (
    calculator,
    simulate_api_failure,
    simulate_temporary_recovery
)
from tools.file_tools import read_file, write_file

tools = {
    "calculator": calculator,
    "read_file": read_file,
    "write_file": write_file,
    "simulate_api_failure": simulate_api_failure,
    "simulate_temporary_recovery": simulate_temporary_recovery
}

def get_tool(tool_name):
    return tools.get(tool_name)


if __name__ == "__main__":
    print(get_tool("calculator"))
    print(get_tool("send_email"))