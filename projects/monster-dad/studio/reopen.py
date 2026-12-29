"""After Studio was closed: library models live only while it is open. Pushes every one back, then rebuilds the cast and all sets, in the order they need.
  .venv\\Scripts\\python.exe projects/monster-dad/studio/reopen.py [sets only: garage.luau living.luau ...]"""
import runpy, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = V / "projects/monster-dad/studio"; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from push import find
KIT = [f"library/town/{n}" for n in "townhouse_b townhouse_c cottage_a market_stall fountain lamp_post flower_bed".split()] + [f"library/props/{n}" for n in "lr_sofa lr_curtain lr_window lr_window_small lr_telly lr_table lr_chair lr_lamp lr_rail town_clock town_clock_broken town_spire leg_cast crisp_a crisp_b crisp_bowl".split()] \
    + [f"library/nature/{n}" for n in "real_bush real_street_a real_street_b real_oak real_oak_far real_pine real_pine_far".split()]
only = sys.argv[1:]; t = time.time()
if not only: sys.argv = ["push_props.py", "monster-dad", "TownKit", *KIT]; runpy.run_path(str(V / "library/mesh/push_props.py"), run_name="__main__")
import studio_mcp, importlib; importlib.reload(studio_mcp); import push; importlib.reload(push); s = push.find("monster-dad"); s.timeout = 600
rd = lambda f: (D / f).read_text(encoding="utf8")
for n, f in dict(PaintedMesh="../../../library/mesh/PaintedMesh.luau", Faces="Faces.luau", Suit="Suit.luau", Mood="mood.luau", Rig="Rig.luau", Beast="Beast.luau").items():
    s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(f)}]=====] m.Parent=S return 1')
for f in only or ["cast.luau", "garage.luau", "living.luau", "road.luau", "square.luau", "hill.luau", "city.luau"]: print(f, str(s.luau(rd(f)))[:160], round(time.time() - t), "s", flush=True)
print(s.luau('''local o={} for _,f in {game.ServerStorage,workspace} do for _,c in f:GetChildren() do local n,z=0,0 for _,d in c:GetDescendants() do if d:IsA("MeshPart") then n+=1 local ok,k=pcall(function() return d.MeshContent.SourceType.Name end) if ok and k=="None" then z+=1 end end end if n>0 then table.insert(o,c.Name.." meshes "..n.." empty "..z) end end end return table.concat(o,"\\n")''')); s.close()
