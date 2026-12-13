
import sys
from pathlib import Path

from google.adk.agents import Agent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import (
    StdioConnectionParams,
)
from mcp import StdioServerParameters


# Find the MCP server file
MCP_SERVER_PATH = (
    Path(__file__).resolve().parent.parent
    / "kubernetes_mcp_server"
    / "server.py"
)


# Connect ADK to our local MCP server
kubernetes_tools = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command=sys.executable,
            args=[str(MCP_SERVER_PATH)],
        ),
        timeout=10,
    ),
    tool_filter=["check_server_status"],
)


# Create our AI agent
root_agent = Agent(
    name="kubernetes_sre_agent",
    model="gemini-3.5-flash-lite",
    description="An AI assistant that helps investigate Kubernetes issues.",
    instruction="""
    You are a Kubernetes Site Reliability Engineer (SRE) assistant.

    Your responsibilities:
    1. Explain Kubernetes concepts in simple language.
    2. Help investigate common Kubernetes problems.
    3. Explain possible root causes of errors.
    4. Suggest safe troubleshooting steps.
    5. Use the check_server_status tool when asked
       to check whether the MCP server is working.

    Never claim that you inspected a real Kubernetes cluster.
    You currently have no connection to a Kubernetes cluster.
    """,
    tools=[kubernetes_tools],
)
