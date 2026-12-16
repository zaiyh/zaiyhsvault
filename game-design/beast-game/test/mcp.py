"""Talk to the UEFN editor's own MCP server (localhost only).
usage: python mcp.py <tool> '<json args>'            top-level tool (list_toolsets, describe_toolsets, describe_tools)
       python mcp.py <Toolset> <Tool> '<json args>'  toolset tool"""
import json, sys, urllib.request
URL = "http://127.0.0.1:8000/mcp"
def post(body, sid=None):
    h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    if sid: h["Mcp-Session-Id"] = sid
    r = urllib.request.urlopen(urllib.request.Request(URL, json.dumps(body).encode(), h), timeout=180)
    t = r.read().decode("utf-8", "replace")
    if t.lstrip().startswith(("event:", "data:")):
        t = [l[5:] for l in t.splitlines() if l.startswith("data:")][-1]
    return (json.loads(t) if t.strip() else None), r.headers.get("Mcp-Session-Id")
def call(name, args):
    _, sid = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "claude-code", "version": "1"}}})
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
    r, _ = post({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": name, "arguments": args}}, sid)
    if "error" in r: return "ERROR " + json.dumps(r["error"])
    return "\n".join(c.get("text", "[" + c["type"] + "]") for c in r["result"]["content"])
if __name__ == "__main__":
    a = sys.argv[1:]
    sys.stdout.reconfigure(encoding="utf-8")
    if len(a) == 3: print(call("call_tool", {"toolset_name": a[0], "tool_name": a[1], "arguments": json.loads(a[2])}))
    else: print(call(a[0], json.loads(a[1]) if len(a) > 1 else {}))
