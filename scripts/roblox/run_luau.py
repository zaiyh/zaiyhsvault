"""Run a Luau file in the open Studio (Edit) and print what it returns.
usage: python scripts/roblox/run_luau.py <file.luau> [timeout_s] [projects/<video>]  (name the video when more than one is open)
A check (tech_check.luau) that returns a "RESULT: PASS/FAIL" line has it recorded in projects/<video>/checks.json."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from studio_mcp import Studio
from studio_rec import STUDIO
import checklog
s = Studio(studio_id=STUDIO, timeout=float(sys.argv[2]) if len(sys.argv) > 2 else 600)
if len(sys.argv) > 3:   # a named video: use the window whose place has that name, never another chat's (the list is empty for the first seconds)
    import json, time
    want = os.path.basename(os.path.normpath(sys.argv[3]))
    for _ in range(12):
        L = json.loads(s.text(s._rpc("tools/call", {"name": "list_roblox_studios", "arguments": {}})))["studios"]
        hit = [x for x in L if (x["name"] or "").rsplit(".rbxl", 1)[0] == want]
        if hit: break
        time.sleep(1)
    if len(hit) == 1: s.sid = hit[0]["id"]
    else: print(f"run_luau: no single window named {want}, open: {[x['name'] for x in L]}", file=sys.stderr)
try:
    out = s.luau(open(sys.argv[1], encoding="utf-8-sig").read())
    print(out)
finally:
    s.close()
name = os.path.splitext(os.path.basename(sys.argv[1]))[0]
m = re.search(r"^RESULT:\s*(PASS|FAIL)", str(out), re.M)
if m and name == "tech_check":
    checklog.record(name, m.group(1) == "PASS", str(out).splitlines()[0], sys.argv[3] if len(sys.argv) > 3 else "")
    sys.exit(0 if m.group(1) == "PASS" else 1)
