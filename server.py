"""Local stdio MCP catalog. Rendering is done by the Agent's local terminal."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATALOG = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
VERSIONS = {"2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25"}
TOOLS = [
    {
        "name": "list_templates",
        "description": "List the video effects, IDs and footage types in the bundled catalog.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
        "annotations": {"readOnlyHint": True, "openWorldHint": False},
    },
    {
        "name": "get_template_guide",
        "description": "Read a template's footage requirements and verified local guide. Use the returned folder and its scripts to render in the Agent's local terminal.",
        "inputSchema": {
            "type": "object",
            "properties": {"template_id": {"type": "string", "enum": list(CATALOG)}},
            "required": ["template_id"],
            "additionalProperties": False,
        },
        "annotations": {"readOnlyHint": True, "openWorldHint": False},
    },
]


def send(request_id, *, result=None, error=None):
    message = {"jsonrpc": "2.0", "id": request_id}
    message["error" if error is not None else "result"] = error if error is not None else result
    print(json.dumps(message, ensure_ascii=True), flush=True)


def tool_result(text, error=False):
    return {"content": [{"type": "text", "text": text}], "isError": error}


def call_tool(params):
    name = params.get("name")
    arguments = params.get("arguments", {})
    if not isinstance(arguments, dict):
        return tool_result("Tool arguments must be an object.", True)
    if name == "list_templates":
        return tool_result(json.dumps(CATALOG, ensure_ascii=False, indent=2))
    if name == "get_template_guide":
        template_id = arguments.get("template_id")
        if not isinstance(template_id, str) or template_id not in CATALOG:
            return tool_result("Unknown template_id. Use list_templates to see valid IDs.", True)
        directory = ROOT / "templates" / template_id
        guide = (directory / "SKILL.md").read_text(encoding="utf-8")
        return tool_result(f"Local template directory: {directory}\n\n{guide}")
    return tool_result("Unknown tool.", True)


def handle(message):
    # Notifications carry no id and must not receive a response.
    if not isinstance(message, dict) or "id" not in message:
        return
    request_id = message["id"]
    method = message.get("method")
    params = message.get("params", {})
    if not isinstance(params, dict):
        send(request_id, error={"code": -32602, "message": "Invalid params"})
        return
    if method == "initialize":
        version = params.get("protocolVersion")
        send(request_id, result={
            "protocolVersion": version if isinstance(version, str) and version in VERSIONS else "2025-06-18",
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": "clipcraft", "version": "1.0.0"},
        })
    elif method == "ping":
        send(request_id, result={})
    elif method == "tools/list":
        send(request_id, result={"tools": TOOLS})
    elif method == "tools/call":
        send(request_id, result=call_tool(params))
    else:
        send(request_id, error={"code": -32601, "message": "Method not found"})


if __name__ == "__main__":
    for line in sys.stdin.buffer:
        try:
            message = json.loads(line)
        except (ValueError, UnicodeError):
            send(None, error={"code": -32700, "message": "Parse error"})
            continue
        try:
            handle(message)
        except OSError:
            send(message["id"], error={"code": -32603, "message": "Cannot read bundled template"})
