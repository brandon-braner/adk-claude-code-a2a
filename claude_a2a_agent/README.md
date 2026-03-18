# Claude A2A Agent

This agent acts as a proxy for the [Claude A2A](https://github.com/ericabouaf/claude-a2a) server. It enables the A2A (Agent-to-Agent) protocol for Claude Code.

## Overview

The `ClaudeA2aAgent` is a `RemoteA2aAgent` that:

1. Automatically starts the `claude-a2a` server if it isn't running.
2. Connects to the server's A2A endpoints at `http://localhost:3008`.
3. Forwards requests to Claude Code and returns the results.

## Configuration

The agent can be configured using environment variables in the `.env` file:

- `CLAUDE_A2A_SERVER_DIR`: Path to the `claude-a2a` installation.

## Usage

This agent is intended to be used as a sub-agent within the larger ADK orchestrator. See the root [README](../README.md) for more information.
