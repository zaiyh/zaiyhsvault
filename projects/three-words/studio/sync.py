"""Pushes the Three Words video's scene modules and Shots.lua into its own Studio, then runs a vault check through that same connection.
  .venv\\Scripts\\python.exe projects/three-words/studio/sync.py [<script.py> <args> ...]      (the connection waits until Studio answers)"""
import hashlib, os, runpy, sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = V / "projects/three-words/studio"; sys.path[:0] = [str(D), str(V / "library/mesh"), str(V / "scripts/roblox")]
import studio_mcp; from push import find
from scenes import MODS, src, rd, film
s = find("three-words"); os.environ["STUDIO_ID"] = os.environ["REC_STUDIO"] = s.sid; s.timeout = 600
stamp = hashlib.sha1("".join(rd(f) for f in [*MODS.values(), "wrist.luau", "setkit.luau", "kitchen_ref.luau", "street_ref.luau", "hospital_ref.luau", "school_ref.luau", "lake_ref.luau", "outfits.txt"]).encode()).hexdigest()[:12]
want = rd("shots_head.lua.txt").replace("@FILM@", film()) % stamp; F = D / "Shots.lua"
if not F.exists() or F.read_text(encoding="utf8") != want: F.write_text(want, encoding="utf8")       # its new time makes every older check stale
put = lambda n, t: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
for n in MODS: put(n, src(n))
put("Shots", want); print("synced", stamp, flush=True)
if len(sys.argv) > 1:
    shut = s.close; s.close = lambda: None; studio_mcp.Studio = lambda *a, **k: s; sys.argv = sys.argv[1:]
    try: runpy.run_path(sys.argv[0], run_name="__main__")
    finally: shut()
else: s.close()
