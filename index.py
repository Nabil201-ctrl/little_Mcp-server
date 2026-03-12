from fastmcp import FastMCP

mcp = FastMCP(
    name="My MCP Server",
    instructions="This is a simple MCP server",
    version= "0.1.0"
    )

@mcp.tool(
        name = "Addition Tool",
        description = "A simple tool to add two numbers"
)
def add_number(a: int, b:int ) -> int:
    return a + b


@mcp.tool(
        name = "Multiplication Tool",
        description = "A simple tool to multiply two numbers"
)
def multiply_number(a: int, b: int) -> int:
    return a * b

""" @mcp.resource()
def get_data():
    return {"message": "Hello, World!"}
 """
if __name__ == "__main__":
    mcp.run()