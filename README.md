# Google ADK A2A Integration

This repository provides an example of how to use the Google Agent Development Kit (ADK) to orchestrate a remote Claude agent using the [A2A (Agent-to-Agent) protocol](https://a2a-protocol.org/).

## Prerequisites

- **Python**: 3.13 or higher.
- **Node.js**: Required to run the Claude A2A server.
- **uv**: Recommended for Python package management.
- **Anthropic API Key**: Required for Claude access.

## Setup

### 1. Claude A2A Server

Install the Claude A2A server following the instructions from its [repository](https://github.com/ericabouaf/claude-a2a):

```bash
# Clone the repository (adjust destination as needed)
git clone https://github.com/ericabouaf/claude-a2a /Users/brandonbraner/a2a-servers/claude-a2a
cd /Users/brandonbraner/a2a-servers/claude-a2a

# Install dependencies
npm install

# Build the project
npm run build
```

### 2. Python Environment

Setting up the project dependencies:

```bash
# Using uv (recommended)
uv sync

# Or using pip
pip install -e .
```

### 3. Environment Variables

Create a `.env` file in the root or in `claude_a2a_agent/`:

```env
ANTHROPIC_API_KEY=your_api_key_here
CLAUDE_A2A_SERVER_DIR=/Users/brandonbraner/a2a-servers/claude-a2a
```

## Running the Agent

This project includes a root agent that orchestrates the remote Claude agent:

```bash
python -m claude_a2a_agent.agent
```

Wait for the "✅ Claude A2A server started successfully" message. The root agent will now be able to delegate tasks to the Claude agent.

## Project Structure

- `claude_a2a_agent/`: Contains the A2A agent definition and server management logic.
  - `agent.py`: Main logic for starting the server and defining the ADK agent.
- `main.py`: Entry point for the orchestrator.
