from typing import Literal
from pydantic import BaseModel, ConfigDict, StrictFloat, StrictInt


class CalculatorArguments(BaseModel):
    model_config = ConfigDict(extra="forbid")

    a: StrictInt | StrictFloat
    b: StrictInt | StrictFloat
    operation: Literal["add", "subtract", "multiply", "divide"]

class ReadFileArguments(BaseModel):
    model_config = ConfigDict(extra="forbid")

    file_path: str


class WriteFileArguments(BaseModel):
    model_config = ConfigDict(extra="forbid")

    file_path: str
    content: str


class EmptyArguments(BaseModel):
    model_config = ConfigDict(extra="forbid")

if __name__ == "__main__":

    arguments = CalculatorArguments(
        a=15,
        b=12,
        operation="multiply"
    )

    print(arguments)
    print(arguments.model_dump())