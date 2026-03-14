from fastapi import FastAPI
from fastapi_mcp import FastApiMCP

app = FastAPI(
    title="Little MCP Server",
    description="A server for the Little MCP project, built with FastAPI.",
    version="1.0.0",
)

@app.post("/mutiply")
def multiply_numbers(a: int, b: int):
    """Multiplies two numbers and returns the result."""
    return {"result": a * b}

@app.post("/add")
def add_numbers(a:int, b:int):
    """Adds two numbers and returns the result."""
    return {"result": a + b}

@app.post("/subtract")
def subtract_numbers(a:int, b:int):
    """Subtracts two numbers and returns the result."""
    return {"result": a - b}

@app.post("/divide")
def divide_numbers(a:int, b:int):
    """Divides two numbers and returns the result."""
    if b == 0:
        return {"error": "Cannot divide by zero."}
    return {"result": a / b}

#2. Converting to an MCP server
mcp = FastApiMCP(app)
mcp.mount_http()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0", port=8000)