"""One StudioMCP connector shared by several scripts, so two Studio windows can work at the same time (zaiyh 2027-01-02: "use multiple studio tabs").
Two connectors at once cut each other off; this keeps ONE and gives each script its own line to it. One script per window still holds: never two scripts on the same place.
  python scripts/roblox/studio_hub.py &      (stays open, listens on this PC only, port 8791)
  STUDIO_HUB=8791 STUDIO_PLACE=f-class python ... &   STUDIO_HUB=8791 STUDIO_PLACE=f-class-b python ... &
Without STUDIO_HUB the scripts start their own connector as before."""
import json, socket, subprocess, sys, threading
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from studio_mcp import _exe
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8791
S = socket.socket(); S.bind(("127.0.0.1", PORT)); S.listen(8)          # a second hub fails here, on purpose
p = subprocess.Popen([_exe()], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); wl, n, who, ready, first = threading.Lock(), 0, {}, threading.Event(), {}
def tell(o):
    with wl: p.stdin.write((json.dumps(o) + "\n").encode()); p.stdin.flush()
def back():
    for line in p.stdout:
        try: m = json.loads(line)
        except ValueError: continue
        if m.get("id") == 0: first.update(m); ready.set(); continue
        c = who.pop(m.get("id"), None)
        if c:
            m["id"] = c[1]
            try:
                with c[2]: c[0].sendall((json.dumps(m) + "\n").encode())
            except OSError: pass
def serve(c):
    global n
    l = threading.Lock()
    try:
        for line in c.makefile("rb"):
            m = json.loads(line)
            if m["method"] == "initialize":
                ready.wait(30)
                with l: c.sendall((json.dumps(dict(first, id=m["id"])) + "\n").encode())
            elif "id" in m:
                with wl: n += 1; k = n
                who[k] = (c, m["id"], l); tell(dict(m, id=k))
    except (OSError, ValueError): pass
    finally: c.close()
threading.Thread(target=back, daemon=True).start()
tell({"jsonrpc": "2.0", "id": 0, "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "hub", "version": "1"}}}); ready.wait(30); tell({"jsonrpc": "2.0", "method": "notifications/initialized"}); print("hub ready on", PORT, flush=True)
try:
    while p.poll() is None:
        S.settimeout(2)
        try: threading.Thread(target=serve, args=(S.accept()[0],), daemon=True).start()
        except socket.timeout: pass
finally: p.kill()
