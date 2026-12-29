# Agent Harness

[![Agent Harness Tests](https://github.com/Amo-Gideon/agent-harness/actions/workflows/tests.yml/badge.svg)](https://github.com/Amo-Gideon/agent-harness/actions/workflows/tests.yml)

**A locally hosted LLM agent harness built with Python and Ollama.**

Agent Harness is an experimental project exploring the core engineering infrastructure behind autonomous AI agents.

Rather than relying entirely on an existing agent framework, this project implements fundamental components from scratch, including tool registration, structured execution, LLM orchestration, error recovery, state management, and task verification.

The goal is to establish a modular foundation for developing more capable, reliable, and extensible agentic systems.

## Key Features

- Local LLM integration using Ollama and Qwen2.5 7B.
- Structured LLM tool calling.
- Centralized tool registration and execution.
- Pydantic-based argument validation.
- Tool execution with bounded exponential backoff.
- LLM communication retries and failure handling.
- Agent state and execution history tracking.
- Acceptance-criteria-based task verification.
- Execution metrics and logging.
- Automated testing with pytest.
- GitHub Actions CI across Python 3.11 and 3.12.

## Architecture

The system follows a modular architecture that separates model communication, tool execution, orchestration, and state management.

### Execution Pipeline

1. The agent receives a task and initializes its execution state.
2. The LLM receives the conversation history and available tool definitions.
3. The model either generates a response or requests one or more tools.
4. Requested tools are resolved through the registry.
5. Arguments are validated against their corresponding Pydantic schemas.
6. Tools are executed with retry handling for transient failures.
7. Execution results or errors are returned to the conversation.
8. The agent continues reasoning until it produces a final response or reaches its iteration limit.
9. Task results are checked against predefined acceptance criteria.

### Core Components

| Component          | Module                 | Responsibility                                         |
| ------------------ | ---------------------- | ------------------------------------------------------ |
| Agent Orchestrator | `main.py`              | Coordinates the agent execution loop.                  |
| LLM Interface      | `llm.py`               | Communicates with Ollama.                              |
| LLM Retry          | `llm_retry.py`         | Handles recoverable LLM communication failures.        |
| Tool Descriptions  | `tool_descriptions.py` | Exposes structured tool definitions to the LLM.        |
| Tool Registry      | `registry.py`          | Registers and retrieves available tools.               |
| Tool Executor      | `executor.py`          | Validates arguments and executes tools.                |
| Tool Retry         | `retry.py`             | Implements bounded exponential backoff.                |
| Schemas            | `schemas.py`           | Defines Pydantic argument validation models.           |
| State Manager      | `state.py`             | Tracks task status, results, errors, and metrics.      |
| Error Handling     | `errors.py`            | Defines custom execution and communication exceptions. |

### Project Structure

```text
agent-harness/
│
├── main.py
├── llm.py
├── llm_retry.py
├── executor.py
├── registry.py
├── retry.py
├── schemas.py
├── state.py
├── errors.py
├── tool_descriptions.py
│
├── tools/
│   ├── calculator.py
│   ├── file_tools.py
│   └── __init__.py
│
├── tests/
│   ├── test_agent_loop.py
│   ├── test_llm.py
│   ├── test_llm_retry.py
│   ├── test_retry.py
│   ├── test_state.py
│   ├── test_tools.py
│   └── __init__.py
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Technology Stack

| Technology     | Purpose                        |
| -------------- | ------------------------------ |
| Python         | Core implementation            |
| Ollama         | Local LLM inference            |
| Qwen2.5 7B     | Language model                 |
| Pydantic       | Structured argument validation |
| Requests       | HTTP communication             |
| Pytest         | Automated testing              |
| GitHub Actions | Continuous integration         |

## Available Tools

The current implementation includes:

| Tool                          | Description                                          |
| ----------------------------- | ---------------------------------------------------- |
| `calculator`                  | Performs basic mathematical operations.              |
| `read_file`                   | Reads text files.                                    |
| `write_file`                  | Writes content to files.                             |
| `simulate_temporary_recovery` | Simulates temporary failures followed by recovery.   |
| `simulate_api_failure`        | Simulates persistent transient failures for testing. |

The persistent-failure simulation is registered internally but is not currently exposed in the LLM tool definitions.

## Reliability and Error Handling

Agent Harness implements separate retry mechanisms for LLM communication and tool execution.

### Tool Retry

Transient tool failures trigger bounded exponential backoff.

The default maximum is three attempts, with delays calculated as:

```python
delay = 2 ** (attempt - 1)
```

Permanent failures, such as argument validation errors, are not retried.

### LLM Retry

The LLM communication layer handles:

- Request timeouts.
- Connection failures.
- Selected recoverable HTTP errors.

Retryable HTTP status codes:

```python
{500, 502, 503, 504}
```

Both retry mechanisms support injectable sleep functions for deterministic testing.

## State Management and Verification

Each agent task maintains structured execution state, including:

- Task description.
- Current status.
- Verification status.
- Iteration/event counter.
- Tool results.
- Conversation messages.
- Execution errors.
- Acceptance criteria.
- Execution metrics.
- Tool execution history.

Task verification compares actual tool results against predefined expected results and checks that no execution errors have been recorded.

## Getting Started

### Prerequisites

- Python 3.11 or later.
- Git.
- [Ollama](https://ollama.com/).

### 1. Clone the repository

```bash
git clone https://github.com/Amo-Gideon/agent-harness.git
cd agent-harness
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Set up Ollama

Pull the required model:

```bash
ollama pull qwen2.5:7b
```

Ensure Ollama is running locally and available at:

```text
http://localhost:11434
```

### 5. Run the agent

```bash
python main.py
```

The current demonstration task exercises the temporary recovery tool and allows the agent to observe the result before producing its final response.

## Testing

Run the complete automated test suite:

```bash
python -m pytest -v
```

**Latest local test run: 39 tests passed.**

The tests cover:

- Tool registration and execution.
- Argument validation.
- Tool failure classification.
- Retry behavior and retry exhaustion.
- LLM communication.
- LLM retry handling.
- Agent state management.
- Agent-loop integration.
- Temporary recovery and failure scenarios.

### Continuous Integration

GitHub Actions automatically runs the test suite on pushes to `main` and pull requests targeting `main`.

The CI workflow uses:

- Python 3.11.
- Python 3.12.

Both environments must pass for the workflow to succeed.

## Current Limitations

Agent Harness is an experimental foundation, not a production-ready autonomous agent platform.

Known limitations include:

- File operations do not yet enforce workspace sandboxing.
- Tool registration and argument schemas are maintained separately.
- The LLM response validation layer can be strengthened.
- Model configuration and endpoint settings are currently hardcoded.
- Agent state is maintained in memory rather than persisted.
- Retry policies do not yet include jitter.
- Task verification currently relies on exact result matching.
- Execution observability and evaluation remain relatively basic.

These limitations provide clear directions for subsequent development.

## Development Roadmap

- [x] Local LLM integration.
- [x] Agent execution loop.
- [x] Structured LLM tool calling.
- [x] Tool registry and execution.
- [x] Pydantic argument validation.
- [x] Tool retry and transient error handling.
- [x] LLM timeout and connection error handling.
- [x] LLM retry and HTTP failure handling.
- [x] Agent state management.
- [x] Acceptance criteria and task verification.
- [x] Execution metrics and tool history.
- [x] Logging.
- [x] Automated unit and integration tests.
- [x] GitHub Actions CI.
- [ ] Secure file-access sandboxing.
- [ ] Unified tool registration and schema definitions.
- [ ] Persistent agent memory and state.
- [ ] Improved response validation.
- [ ] Advanced evaluation and observability.
- [ ] More comprehensive end-to-end testing.

## Long-Term Direction

The long-term goal is to extend this foundation toward more capable agentic systems, exploring:

- Modular agent architectures.
- Planning and multi-step execution.
- Persistent and adaptive memory.
- Agent evaluation and reliability.
- Self-improvement and learning from execution experience.
- More advanced tool-use and computer-use capabilities.

---

**Built as part of an ongoing journey into AI Engineering and autonomous agent systems.**
