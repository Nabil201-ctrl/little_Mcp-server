# Little MCP Server

Minimal Model Context Protocol server with math tools, built in Python.

**Keywords:** mcp, fastmcp, fastapi, python, ai-tools, model-context-protocol

## Stdio Server

```bash
pip install -r requirements.txt
python index.py
```

Inspect with MCP Inspector:

```bash
npx @modelcontextprotocol/inspector python index.py
```

## HTTP Server

```bash
python FastServer/server.py
npx @modelcontextprotocol/inspector http://localhost:8000
```

## License

MIT