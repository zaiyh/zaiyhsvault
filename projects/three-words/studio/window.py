"""Lists open Studio windows; exits 1 unless exactly one is three-words. Run before anything that writes to Studio: run_luau falls back to another window when the name is missing."""
import json, sys, time
sys.path.insert(0, "scripts/roblox")
from studio_mcp import Studio
s = Studio(timeout=30); wait = int(sys.argv[1]) if len(sys.argv) > 1 else 5; hit = []; L = []
for _ in range(wait):
    L = json.loads(s.text(s._rpc("tools/call", {"name": "list_roblox_studios", "arguments": {}})))["studios"]
    hit = [x for x in L if (x["name"] or "").rsplit(".rbxl", 1)[0] == "three-words"]
    if hit: break
    time.sleep(1)
s.close(); print([x["name"] for x in L], hit[0]["id"] if len(hit) == 1 else "NOT OPEN"); sys.exit(0 if len(hit) == 1 else 1)
