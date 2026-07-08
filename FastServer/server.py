from fastapi import FastAPI
from fastapi_mcp import FastApiMCP

app = FastAPI(
    title="Little MCP Server",
    description="FastAPI server exposing math tools via MCP.",
    version="1.0.0",
)


@app.post("/multiply")
def multiply_numbers(a: int, b: int):
    return {"result": a * b}


@app.post("/add")
def add_numbers(a: int, b: int):
    return {"result": a + b}


@app.post("/subtract")
def subtract_numbers(a: int, b: int):
    return {"result": a - b}


@app.post("/divide")
def divide_numbers(a: int, b: int):
    if b == 0:
        return {"error": "Cannot divide by zero."}
    return {"result": a / b}


mcp = FastApiMCP(app)
mcp.mount_http()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)