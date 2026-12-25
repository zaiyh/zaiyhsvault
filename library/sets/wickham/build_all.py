"""Rebuild Wickham from the land up, in order. Usage (REC_STUDIO set):
  .venv\\Scripts\\python.exe library/sets/wickham/build_all.py [first stage]
Stages: terrain, buildings, dress1, dress2, dress3, dress4, nature, interiors, life, ... and zfight last (separates faces that would flicker). The land is laid in its own call because
terrain filled in a script cannot be ray-cast in that same script."""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, "..", "..", ".."))
py = os.path.join(root, ".venv", "Scripts", "python.exe")
stages = ["terrain", "buildings", "bridge", "dress1", "dress2", "dress3", "dress4", "nature", "interiors", "hall", "life", "road_check", "path7", "zfight"]
start = stages.index(sys.argv[1]) if len(sys.argv) > 1 else 0
for s in stages[start:]:
    if s == "zfight": cmd = [py, os.path.join(root, "scripts", "roblox", "zfight_fix.py"), "projects/streetlight"]   # last: no two faces left sharing a plane (walls that flicker)
    elif s == "path7": cmd = [py, os.path.join(root, "scripts", "roblox", "run_luau.py"), os.path.join(here, "path7.luau"), "60", "projects/streetlight"]
    elif s == "terrain": cmd = [py, os.path.join(root, "scripts", "roblox", "run_luau.py"), os.path.join(here, "terrain.luau"), "400", "projects/streetlight"]
    else: cmd = [py, os.path.join(here, "run_wick.py"), s if s == "buildings" else "props+" + ("tableware+" if s in ("interiors", "hall") else "") + s, "400"]
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=root, encoding="utf-8", errors="replace")
    last = (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or ["?"])[-1]
    print(s, "->", last[:300])
    if r.returncode != 0: print((r.stderr or "")[-600:]); sys.exit(1)
