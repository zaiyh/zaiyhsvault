"""anim_call.py <calls.json>  : runs animation-mcp tools in one session. calls = [["tool", {args}], ...]; {"$sid": true} style is not used, ids are read by hand."""
import asyncio, json, os, sys, base64; from pathlib import Path
from mcp import ClientSession, StdioServerParameters; from mcp.client.stdio import stdio_client
H = Path(__file__).resolve().parent
async def main():
    env = dict(os.environ, PYTHONPATH=str(H / "animation-mcp/server"), ANIMMCP_ENGINE="fallback", ANIMMCP_EXPORT_DIR=str(H / "anim-out"), PYTHONUTF8="1")
    async with stdio_client(StdioServerParameters(command=sys.executable, args=["-c", "from animation_mcp.server import main; main()"], env=env)) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            if sys.argv[1] == "--list":
                for t in (await s.list_tools()).tools: print(t.name, "|", (t.description or "")[:160].replace("\n", " "), "|", list(t.inputSchema.get("properties", {})))
                return
            for i, (n, a) in enumerate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))):
                x = await s.call_tool(n, a); print("##", n, "ERROR" if x.isError else "ok")
                for k, c in enumerate(x.content):
                    if c.type == "text": print(c.text[:6000])
                    elif c.type == "image": f = H / f"anim-out/{Path(sys.argv[1]).stem}_{i}_{k}.png"; f.parent.mkdir(exist_ok=True); f.write_bytes(base64.b64decode(c.data)); print("image", f)
asyncio.run(main())
