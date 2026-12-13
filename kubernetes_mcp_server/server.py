
from mcp.server.mcpserver import MCPServer

# Create our MCP server
mcp = MCPServer("Kubernetes SRE Tools")


# Register our first MCP tool
@mcp.tool()
def check_server_status() -> str:
    """
    Check whether our MCP server is working.
    """
    return "Kubernetes SRE MCP server is working successfully!"


# Start the MCP server
if __name__ == "__main__":
    mcp.run()
