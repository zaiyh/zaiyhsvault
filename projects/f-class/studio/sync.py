"""Pushes the F Class scene modules and Shots.lua into its own Studio, then runs a vault check through that same connection.
  .venv\\Scripts\\python.exe projects/f-class/studio/sync.py [<script.py> <args> ...]      (the connection waits until Studio answers)"""
import hashlib, os, runpy, sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = V / "projects/f-class/studio"; sys.path[:0] = [str(D), str(V / "library/mesh"), str(V / "scripts/roblox")]
import studio_mcp; from push import find
from scenes import MODS, src, rd, film
s = find("f-class"); os.environ["STUDIO_ID"] = os.environ["REC_STUDIO"] = s.sid; s.timeout = 600
stamp = hashlib.sha1("".join(rd(f) for f in [*MODS.values(), "stage.luau", "shatter_data.luau", "setkit.luau", "hall_ref.luau", "chapel_ref.luau"]).encode()).hexdigest()[:12]
want = rd("shots_head.lua.txt").replace("@FILM@", film()) % stamp; F = D / "Shots.lua"
if not F.exists() or F.read_text(encoding="utf8") != want: F.write_text(want, encoding="utf8")       # its new time makes every older check stale
put = lambda n, t: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
# Moon Animator's window lies over the recorder's picture and also fools the camera ruler: hidden before every check and recording (2026-12-31)
s.luau('local f=game:GetService("CoreGui"):FindFirstChild("MoonAnimator2Gui") for _,g in f and f:GetChildren() or {} do if g:IsA("ScreenGui") then g.Enabled=false end end return 1')
# Studio draws a thin box round whatever the mouse is over, and it got into pictures (2027-01-02): out while filming, back at the end
HOVER = 'local G=game:GetService("CoreGui") for _,n in {"DraggerUI","KojoGizmos"} do local x=G:FindFirstChild(n) if x then _G["H"..n]=x x.Parent=nil end end return 1'
BACK = 'for _,n in {"DraggerUI","KojoGizmos"} do local x=_G["H"..n] if x then x.Parent=game:GetService("CoreGui") _G["H"..n]=nil end end return 1'
for n in MODS: put(n, src(n))
put("Shots", want); print("synced", stamp, flush=True)
if len(sys.argv) > 1: s.luau(HOVER)
if len(sys.argv) > 1:
    shut = s.close; s.close = lambda: None; studio_mcp.Studio = lambda *a, **k: s; sys.argv = sys.argv[1:]
    try: runpy.run_path(sys.argv[0], run_name="__main__")
    finally:
        try: s.luau(BACK)
        finally: shut()
else: s.close()
