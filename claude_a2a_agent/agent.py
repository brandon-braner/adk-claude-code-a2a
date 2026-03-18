import os
import subprocess
import sys
import time
import urllib.request
import urllib.error

from google.adk.agents import Agent
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent

CLAUDE_A2A_URL = "http://localhost:3008"
CLAUDE_A2A_HEALTH_URL = f"{CLAUDE_A2A_URL}/.well-known/agent-card.json"
CLAUDE_A2A_SERVER_DIR = os.getenv("CLAUDE_A2A_SERVER_DIR")
CLAUDE_A2A_LOG_FILE = "/tmp/claude_a2a_server.log"
STARTUP_TIMEOUT_SECONDS = 15
POLL_INTERVAL_SECONDS = 1


def _is_server_running() -> bool:
    """Check if the Claude A2A server is reachable."""
    try:
        req = urllib.request.Request(CLAUDE_A2A_HEALTH_URL, method="GET")
        with urllib.request.urlopen(req, timeout=3) as resp:
            return resp.status == 200
    except (urllib.error.URLError, OSError):
        return False


def _ensure_claude_a2a_server():
    """Start the Claude A2A server if it is not already running."""
    if _is_server_running():
        print(f"✅ Claude A2A server is already running at {CLAUDE_A2A_URL}")
        return

    print(f"⏳ Claude A2A server not detected at {CLAUDE_A2A_URL}. Starting it...")

    log_file = open(CLAUDE_A2A_LOG_FILE, "a")
    subprocess.Popen(
        ["npm", "run", "dev"],
        cwd=CLAUDE_A2A_SERVER_DIR,
        stdout=log_file,
        stderr=log_file,
        start_new_session=True,
    )

    # Poll until the server is healthy or we time out
    deadline = time.time() + STARTUP_TIMEOUT_SECONDS
    while time.time() < deadline:
        time.sleep(POLL_INTERVAL_SECONDS)
        if _is_server_running():
            print(f"✅ Claude A2A server started successfully at {CLAUDE_A2A_URL}")
            print(f"📝 Server logs: {CLAUDE_A2A_LOG_FILE}")
            return

    print(
        f"⚠️  Claude A2A server did not become healthy within {STARTUP_TIMEOUT_SECONDS}s. "
        f"Check logs at {CLAUDE_A2A_LOG_FILE}",
        file=sys.stderr,
    )


# Ensure the Claude A2A server is running before creating the remote agent
_ensure_claude_a2a_server()

claude_agent = RemoteA2aAgent(
    name="claude_agent",
    description="A remote Claude agent accessible via A2A protocol. Delegate any task to this agent.",
    agent_card=CLAUDE_A2A_HEALTH_URL,
)

root_agent = Agent(
    model="gemini-2.0-flash",
    name="root_agent",
    instruction="""You are a helpful orchestrator agent. You have access to a remote Claude agent.
Delegate all user requests to the claude_agent sub-agent and relay its responses back to the user.""",
    sub_agents=[claude_agent],
)
