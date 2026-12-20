from registry import get_tool
from pydantic import ValidationError
from errors import TransientToolError
from schemas import (
    CalculatorArguments,
    ReadFileArguments,
    WriteFileArguments,
    EmptyArguments
)

tool_schemas = {
    "calculator": CalculatorArguments,
    "read_file": ReadFileArguments,
    "write_file": WriteFileArguments,
    "simulate_api_failure": EmptyArguments,
    "simulate_temporary_recovery": EmptyArguments
}


def execute_tool(tool_name, arguments):
    selected_tool = get_tool(tool_name)

    if selected_tool is None:
        return {
        "success": False,
        "result": None,
        "error": "Tool not found",
        "error_type": "tool_not_found"
    }   

    tool = tool_schemas.get(tool_name)

    if tool is None:
        return {
        "success": False,
        "result": None,
        "error": "Tool not found",
        "error_type": "tool_not_found"
    }

    try:
        validated_arguments = tool.model_validate(arguments)
    
    except ValidationError as error:
        return {
            "success": False,
            "result": None,
            "error": str(error),
            "error_type": "validation_error"
        }

    try:
        
        result = selected_tool(**validated_arguments.model_dump())

        return {
            "success" : True,
            "result": result,
            "error": None,
            "error_type": None
        }


    except TransientToolError as error:
        return {
            "success" : False,
            "result": None,
            "error": str(error),
            "error_type": "transient_error"
        }
        
    except Exception as error:
        return {
            "success": False,
            "result": None,
            "error": str(error),
            "error_type": "execution_error"
        }

if __name__ == "__main__":
    
    print(execute_tool("calculator", {
        "a": 15,
        "b": 12,
        "operation": "multiply"
    }))

    print(execute_tool("calculator", {
        "a": 15,
        "b": 0,
        "operation": "divide"
    }))

    print(execute_tool("send_email", {}))


    print(execute_tool("write_file", {
        "file_path": "agent_report.txt",
        "content": "My agent harness can now write files!"
    }))

    print(execute_tool("read_file", {
        "file_path": "agent_report.txt"
    }))

    print(execute_tool("calculator", {
        "a": "fifteen",
        "b": 12,
        "operation": "multiply"
    }))