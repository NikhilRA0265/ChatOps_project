
import anyio
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters


# Find our MCP server file
server_file = Path(__file__).with_name("server.py")

# Tell the client how to start the server
server_parameters = StdioServerParameters(
    command=sys.executable,
    args=[str(server_file)]
)


async def main():

    # Start the server and establish communication
    async with Client(server_parameters) as client:

        print("\nConnected to MCP server!")

        # Discover available tools
        tools = await client.list_tools()

        print("\nAvailable MCP tools:")

        for tool in tools.tools:
            print("-", tool.name)

        # Execute our test tool
        result = await client.call_tool(
            "check_server_status",
            {}
        )

        print("\nTool response:")

        for item in result.content:
            if hasattr(item, "text"):
                print(item.text)


if __name__ == "__main__":
    anyio.run(main)
