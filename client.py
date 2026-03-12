import asyncio
from fastmcp import Client

client = Client("http://localhost:8000/mcp")

async def main(a, b):
    async with client:
        result = await client.call_tool("add_number", a=a, b=b)
        print(result)

asyncio.run(main(5, 3))