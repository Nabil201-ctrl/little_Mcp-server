from fastmcp import FastMCP

mcp = FastMCP(
    name="Little MCP Server",
    instructions="Simple MCP server with math tools.",
    version="0.1.0",
)


@mcp.tool(name="add", description="Add two numbers")
def add_number(a: int, b: int) -> int:
    return a + b


@mcp.tool(name="multiply", description="Multiply two numbers")
def multiply_number(a: int, b: int) -> int:
    return a * b


if __name__ == "__main__":
    mcp.run()