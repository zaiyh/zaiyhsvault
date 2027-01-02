"""Tiny JSON-RPC client for Roblox Studio's own MCP server (StudioMCP.exe, one JSON object per line on stdio).
Lets a script call execute_luau / screen_capture in a loop without one chat tool call per frame.
usage: from studio_mcp import Studio; s = Studio(); s.luau("return 1"); png_bytes = s.capture()"""
import base64, glob, json, os, socket, subprocess, threading, queue

def _exe():
    vs = glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Roblox\Versions\*\StudioMCP.exe"))
    return max(vs, key=os.path.getmtime)

class _Line:                                                    # a line to studio_hub.py (env STUDIO_HUB=port), which shares one connector between scripts
    def __init__(self, port):
        self.s = socket.create_connection(("127.0.0.1", int(port)), 10); self.s.settimeout(None); self.stdin = self.s.makefile("wb"); self.stdout = self.s.makefile("rb")
    def kill(self): self.s.shutdown(socket.SHUT_RDWR); self.s.close()

class Studio:
    def __init__(self, studio_id=None, timeout=120):
        self.p = _Line(os.environ["STUDIO_HUB"]) if os.environ.get("STUDIO_HUB") else subprocess.Popen([_exe()], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.q, self.n, self.timeout = queue.Queue(), 0, timeout
        threading.Thread(target=self._read, daemon=True).start()
        self._rpc("initialize", {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "rec", "version": "1"}})
        self._send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        self.sid = studio_id
        if not self.sid:
            r = self.call("list_roblox_studios", {})
            self.sid = r  # caller picks; see pick()

    def _read(self):
        for line in self.p.stdout:
            try: self.q.put(json.loads(line))
            except ValueError: pass

    def _send(self, o):
        self.p.stdin.write((json.dumps(o) + "\n").encode()); self.p.stdin.flush()

    def _rpc(self, method, params):
        self.n += 1; i = self.n
        self._send({"jsonrpc": "2.0", "id": i, "method": method, "params": params})
        while True:
            m = self.q.get(timeout=self.timeout)
            if m.get("id") == i:
                if "error" in m: raise RuntimeError(m["error"])
                return m["result"]

    def call(self, tool, args):
        if isinstance(self.sid, str): args = dict(args, studio_id=self.sid)
        return self._rpc("tools/call", {"name": tool, "arguments": args})

    def text(self, r):
        return "".join(c.get("text", "") for c in r.get("content", []) if c.get("type") == "text")

    def luau(self, code):
        r = self.call("execute_luau", {"code": code, "datamodel_type": "Edit"})
        if r.get("isError"): raise RuntimeError(self.text(r))
        return self.text(r)

    def capture(self, cid="rec"):
        r = self.call("screen_capture", {"capture_id": cid, "datamodel_type": "Edit"})   # required since the 2026-12 Studio MCP update
        for c in r.get("content", []):
            if c.get("type") == "image": return base64.b64decode(c["data"])
        raise RuntimeError("no image: " + self.text(r)[:300])

    def close(self):
        try: self.p.kill()
        except Exception: pass
