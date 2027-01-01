"""Pushes this video's scene modules and Shots.lua into its own Studio, then runs a vault check through that same connection.
  .venv\\Scripts\\python.exe projects/three-knocks/studio/sync.py [<script.py> <args> ...]"""
import hashlib, os, runpy, sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = V / "projects/three-knocks/studio"; sys.path[:0] = [str(D), str(V / "library/mesh"), str(V / "scripts/roblox")]
import studio_mcp; from push import find
from scenes import MODS, src, rd, film
s = find("three-knocks"); os.environ["STUDIO_ID"] = os.environ["REC_STUDIO"] = s.sid; os.environ["REC_POLISH"] = "0"; s.timeout = 600
stamp = hashlib.sha1("".join(rd(f) for f in [*MODS.values(), "acting.luau", "cast.luau", "setkit.luau", "housekit.luau", "dress.luau", "home_ref.luau", "porch_ref.luau", "rooms_ref.luau", "class_ref.luau", "park_ref.luau", "shop_ref.luau", "photo_ref.luau", "other_ref.luau", "placekit.luau", "grass.luau", "shadowhair.luau", "bedding.luau"]).encode()).hexdigest()[:12]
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
