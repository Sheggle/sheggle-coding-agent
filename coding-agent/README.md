# DSPy Coding Agent

A simple terminal-based coding agent built with DSPy that can read files, write files, and execute shell commands.

## Features

- **File Operations**: Read and write files
- **Command Execution**: Run shell commands with output capture
- **Directory Listing**: Browse directory contents
- **Natural Language Interface**: Use DSPy to understand requests in plain English
- **Conversation History**: Maintains context across interactions

## Requirements

- Python 3.11+
- OpenAI API key
- uv package manager

## Setup

1. **Install dependencies** (already done if using uv):
   ```bash
   uv sync
   ```

2. **Set up your OpenAI API key**:
   ```bash
   export OPENAI_API_KEY='your-api-key-here'
   ```

   Or create a `.env` file:
   ```bash
   cp .env.example .env
   # Edit .env and add your API key
   ```

## Usage

Run the agent:
```bash
uv run python main.py
```

### Example Interactions

- `read the file example.txt`
- `write 'hello world' to test.txt`
- `run the command 'ls -la'`
- `list the current directory`
- `what files are in /tmp?`

### Commands

- `help` - Show available tools
- `clear` - Clear conversation history
- `quit` or `exit` - Exit the agent

## Architecture

- **tools.py**: File operations and command execution functions
- **agent.py**: DSPy-based agent that selects and executes tools
- **ui.py**: Terminal UI using prompt_toolkit
- **main.py**: Entry point

## How It Works

1. User enters a request in natural language
2. DSPy analyzes the request using chain-of-thought reasoning
3. Agent selects the appropriate tool and extracts arguments
4. Tool is executed and results are returned
5. Conversation history is maintained for context

## Model

By default, uses `gpt-4o-mini` for cost-effectiveness. You can change this in `agent.py` by modifying the `CodingAgent` constructor.

## Security Note

This agent executes shell commands with user-level permissions. Use with caution and never run untrusted commands.
