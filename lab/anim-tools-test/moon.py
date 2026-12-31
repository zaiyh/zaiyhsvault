"""One Moon Animator server kept open: from moon import Moon; m=Moon(); m("moon_status")"""
import subprocess, json, os; from pathlib import Path
D = next((p for p in (Path(__file__).resolve().parents[2] / "out/tools/moon-animator-mcp", Path(__file__).resolve().parent / "moon-animator-mcp") if p.exists()), None) or exit("moon-animator-mcp is not on this computer")
class Moon:
    def __init__(s):
        s.p = subprocess.Popen(["node", "bin/moon-animator-mcp.mjs"], cwd=D, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env={**os.environ, "MOON_MCP_NO_UPDATE_CHECK": "1"}, text=True, encoding="utf8"); s.i = 0
        s.rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "x", "version": "1"}}); s.p.stdin.write('{"jsonrpc":"2.0","method":"notifications/initialized"}\n'); s.p.stdin.flush()
        import time
        for _ in range(20):
            if s("moon_status").get("connected"): return
            time.sleep(1)
        raise SystemExit("Moon not connected")
    def rpc(s, m, p):
        s.i += 1; s.p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": s.i, "method": m, "params": p}) + "\n"); s.p.stdin.flush()
        while True:
            r = json.loads(s.p.stdout.readline())
            if r.get("id") == s.i: return r.get("result") or r
    def __call__(s, tool, a=None, save=None):
        r = s.rpc("tools/call", {"name": tool, "arguments": a or {}}); out = {}
        for c in r.get("content", []):
            if c["type"] == "image" and save: import base64; Path(save).write_bytes(base64.b64decode(c["data"]))
            if c["type"] == "text":
                try: out.update(json.loads(c["text"]))
                except Exception: out["text"] = c["text"]
        if r.get("isError") or "error" in r: raise RuntimeError(str(out or r)[:600])
        return out
    def close(s): s.p.kill()
