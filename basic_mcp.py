from fastmcp import FastMCP
mcp = FastMCP(
    name = "Slmple MCP Server"
)

@mcp.tool
def add(a:int, b:int)-> int:
    """ Accept two numbers and return some of those number"""
    return a + b

mcp.run(transport="streamable-http")