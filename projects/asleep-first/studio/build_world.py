"""Makes the plain cast and the sets in this video's own Studio, kept in ServerStorage.   build_world.py [CAST] [STREET] [HOUSE] [OTHER] ...   (none = all). A new set: write <name>_ref.luau and add it to SETS."""
import subprocess, sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = Path(__file__).resolve().parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
SETS = ["STREET", "HOUSE", "OTHER", "BATH", "SCHOOL", "LOST", "DREAM", "HILL", "SQUARE", "LAKE", "CLOUDS"]
KIT = ["nature/real_oak", "nature/real_oak_far", "town/fountain"]      # real trees and a fountain from library/ for HILL, SQUARE, LAKE. Their meshes live only while Studio is open: after a restart build those three again
if not sys.argv[1:] or {"HILL", "SQUARE", "LAKE"} & set(sys.argv[1:]): subprocess.run([sys.executable, str(V / "library/mesh/push_props.py"), "asleep-first", "Kit", *[str(V / "library" / k) for k in KIT]], check=True, stdout=subprocess.DEVNULL)
rd = lambda f: (D / f).read_text(encoding="utf8"); s = find("asleep-first"); s.timeout = 55; want = sys.argv[1:] or ["CAST", *SETS]
print(s.luau('local L=game.Lighting local o={} for k,v in {GlobalShadows=true,LightingStyle=Enum.LightingStyle.Realistic,PrioritizeLightingQuality=true} do local ok,e=pcall(function() L[k]=v end) o[#o+1]=k.."="..tostring(ok and L[k] or e) end return table.concat(o,", ")'))   # a blank place opens with soft light and no shadows
for n in ("Strong", "Faces", "Rig", "World"): s.luau(f'local S=game.ServerStorage if not S:FindFirstChild("Worlds") then local f=Instance.new("Folder") f.Name="Worlds" f.Parent=S end local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(n + ".luau")}]=====] m.Parent=S return 1')
for n in want:
    if n == "CAST": print("CAST", s.luau(rd("cast.luau")), flush=True); continue
    print(n, s.luau(f'_G.SET="{n}"\n' + rd("roughset.luau") + "\n" + rd(n.lower() + "_ref.luau") + f'\nfor _,p in {{SS.Worlds,workspace}} do local o=p:FindFirstChild("SET_{n}") if o then o:Destroy() end end W.save(K) K.Parent=SS.Worlds return #K:GetChildren().." parts"'), flush=True)
s.close()
