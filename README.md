# Agent Harness

**A locally hosted LLM agent harness built with Python and Ollama.**

Agent Harness is an experimental project focused on understanding and engineering the core infrastructure behind autonomous AI agents.

Rather than relying entirely on an agent framework, this project builds the fundamental components from scratch: tool execution, orchestration, state management, error handling, retries, and task verification.

The goal is to develop a reliable foundation for building more capable autonomous AI systems.

## Project Goals

- Understand how LLM-powered agents reason and interact with tools.
- Build a modular agent execution and orchestration system.
- Implement reliable tool execution and error recovery.
- Maintain agent state and execution history.
- Verify task completion against explicit acceptance criteria.
- Develop a foundation for more advanced agentic systems.

## Architecture

The current implementation includes:

| Component       | Responsibility                                           |
| --------------- | -------------------------------------------------------- |
| LLM Interface   | Communicates with locally hosted models through Ollama.  |
| Agent Loop      | Coordinates reasoning, tool execution, and observations. |
| Tool Registry   | Registers and retrieves available tools.                 |
| Tool Executor   | Validates arguments and executes tools.                  |
| Retry Mechanism | Retries operations that encounter transient errors.      |
| State Manager   | Tracks task status, results, messages, and errors.       |
| Verification    | Checks execution results against acceptance criteria.    |

## Technology Stack

- **Language:** Python
- **LLM Runtime:** Ollama
- **Model:** Qwen2.5 7B
- **Validation:** Pydantic
- **HTTP Client:** Requests
- **Testing:** Pytest

## Current Capabilities

- Local LLM integration.
- Structured tool definitions and registration.
- Calculator and file-operation tools.
- Argument validation using Pydantic.
- Structured tool execution results.
- Transient error handling and retry logic.
- Agent state tracking.
- Acceptance-criteria-based task verification.
- Automated unit tests.

## Getting Started

### Prerequisites

- Python 3.11+
- Git
- Ollama
- Qwen2.5 7B model

### Clone the repository

```bash
git clone https://github.com/Amo-Gideon/agent-harness.git
cd agent-harness
```

### Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
pip install requests pydantic pytest
```

### Set up Ollama

Install Ollama and pull the model:

```bash
ollama pull qwen2.5:7b
```

Ensure Ollama is running locally.

### Run the agent

```bash
python main.py
```

## Testing

Run the automated test suite:

```bash
python -m pytest -v
```

The current development milestone includes 19 passing unit tests covering tool execution, retry behavior, and agent state management.

## Development Roadmap

- [x] Local LLM integration
- [x] Agent execution loop
- [x] Tool registry and execution
- [x] Structured argument validation
- [x] Retry and transient error handling
- [x] Agent state management
- [x] Acceptance criteria and task verification
- [x] Initial automated unit tests
- [ ] Agent-loop integration testing
- [ ] Improved file-access security
- [ ] LLM timeout and failure handling
- [ ] Logging and observability
- [ ] End-to-end testing
- [ ] Agent Harness v1.0 release

## Project Status

**Active development — pre-v1.0**

This project is being developed incrementally as an engineering exploration of autonomous agent infrastructure. Its architecture and capabilities are still evolving.

## Long-Term Direction

The long-term goal is to use this foundation to explore more advanced autonomous systems, including agent reliability, evaluation, memory, continual learning, and adaptive decision-making.

---

**Built as part of an ongoing journey into Agentic AI Engineering.**
