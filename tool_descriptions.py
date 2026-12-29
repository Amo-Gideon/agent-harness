tool_descriptions = [
    {
        "name": "read_file",
        "description": "Reads the contents of a text file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read."
                }
            },
            "required": ["file_path"],
            "additionalProperties": False
        }
    },

    {
        "name": "write_file",
        "description": "Writes contents into a file",
        "parameters":{
            "type":"object",
            "properties":{
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write."
                },
                "content":{
                    "type": "string",
                    "description": "Content to be added into file"
                }
            },
            "required": ["file_path", "content"],
            "additionalProperties": False
        }
    },

    {
        "name": "calculator",
        "description": "calculates two numbers",
        "parameters":{
            "type":"object",
            "properties":{
                "a":{
                    "type": "number",
                    "description": "The first number."
                },
                "b":{
                    "type": "number",
                    "description": "The second number."
                },
                "operation":{
                    "type": "string",
                    "enum": ["add", "subtract", "multiply", "divide"],
                    "description": "Mathematical operation."
                }
            },
            "required": ["a", "b", "operation"],
            "additionalProperties": False
        }
    },
    {
        "name": "simulate_temporary_recovery",
        "description": "Simulates an API request that temporarily fails twice before succeeding.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        }
    }
]


def get_tool_definitions():
    definitions = []

    for tool in tool_descriptions:
        definitions.append({
            "type": "function",
            "function": tool
        })

    return definitions

if __name__ == "__main__":
    print(get_tool_definitions())