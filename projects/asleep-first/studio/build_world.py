"""Makes the plain cast and the sets in this video's own Studio, kept in ServerStorage.   build_world.py [CAST] [STREET] [HOUSE] [OTHER] ...   (none = all). A new set: write <name>_ref.luau and add it to SETS."""
import subprocess, sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = Path(__file__).resolve().parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
SETS = ["STREET", "HOUSE", "OTHER", "BATH", "SCHOOL", "LOST", "DREAM", "HILL", "SQUARE", "LAKE", "CLOUDS"]
DETAIL = {"STREET", "HOUSE", "OTHER", "HILL", "SQUARE", "LOST"}      # the finished places: detail.luau goes in front of these (push_kit.py first)
KIT = ["nature/real_pine_far", "nature/real_oak", "nature/real_oak_far", "town/fountain", "props/town_clock", "props/town_spire"]      # real trees and a fountain from library/ for HILL, SQUARE, LAKE, OTHER. Their meshes live only while Studio is open: after a restart build those four again
if not sys.argv[1:] or {"HILL", "SQUARE", "LAKE", "OTHER"} & set(sys.argv[1:]): subprocess.run([sys.executable, str(V / "library/mesh/push_props.py"), "asleep-first", "Kit", *[str(V / "library" / k) for k in KIT]], check=True, stdout=subprocess.DEVNULL)
rd = lambda f: (D / f).read_text(encoding="utf8"); s = find("asleep-first"); s.timeout = 55; want = sys.argv[1:] or ["CAST", *SETS]
print(s.luau('local L=game.Lighting local o={} for k,v in {GlobalShadows=true,LightingStyle=Enum.LightingStyle.Realistic,PrioritizeLightingQuality=true} do local ok,e=pcall(function() L[k]=v end) o[#o+1]=k.."="..tostring(ok and L[k] or e) end return table.concat(o,", ")'))   # a blank place opens with soft light and no shadows
for n in ("Strong", "Faces", "Rig", "World"): s.luau(f'local S=game.ServerStorage if not S:FindFirstChild("Worlds") then local f=Instance.new("Folder") f.Name="Worlds" f.Parent=S end local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(n + ".luau")}]=====] m.Parent=S return 1')
def store(i, n):      # the cast's shoes: free store models, put into the open Studio place (not on the computer) when they are missing
    if s.luau(f'local S=game.ServerStorage if not S:FindFirstChild("Store") then local f=Instance.new("Folder") f.Name="Store" f.Parent=S end return tostring(S.Store:FindFirstChild("{i}")~=nil)').strip().strip('"') == "true": return
    s.luau('if _G.HOLD then _G.HOLD:Disconnect() _G.HOLD=nil end local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Fixed c.CFrame=CFrame.new(0,500,0) _G.B={} for _,x in workspace:GetChildren() do _G.B[x]=1 end return 1')   # Studio turns an inserted model the way the camera looks: always the same way
    s.call("insert_asset", {"assetId": i, "assetName": n, "assetType": "Model", "datamodel_type": "Edit"})
    print("store", n, s.luau(f'local m=Instance.new("Model") m.Name="{i}" for _,x in workspace:GetChildren() do if not _G.B[x] and not x:IsA("Terrain") and not x:IsA("Camera") then x.Parent=m end end for _,x in m:GetDescendants() do if x:IsA("LuaSourceContainer") or x:IsA("Sound") then x:Destroy() elseif x:IsA("BasePart") then x.Anchored=true end end m.Parent=game.ServerStorage.Store return #m:GetDescendants()'), flush=True)
for n in want:
    if n == "CAST": s.timeout = 170; store("8924757886", "Sneakers"); store("113368060863372", "Boot")
    if n == "CAST": print("CAST", s.luau(rd("cast.luau")), flush=True); s.timeout = 55; continue
    print(n, s.luau(f'_G.SET="{n}"\n' + rd("roughset.luau") + "\n" + (rd("detail.luau") + "\n" if n in DETAIL else "") + rd(n.lower() + "_ref.luau") + f'\nfor _,p in {{SS.Worlds,workspace}} do local o=p:FindFirstChild("SET_{n}") if o then o:Destroy() end end W.save(K) K.Parent=SS.Worlds return #K:GetChildren().." parts"'), flush=True)
    if n in DETAIL:      # no two faces in one plane: the scan record.py uses, moving the smaller part .04 until nothing is left
        s.timeout = 200; zf = (V / "scripts/roblox/zfight_scan.luau").read_text(encoding="utf8").replace("local FIX = false", "local FIX = true"); z2 = zf.replace('workspace:FindFirstChild("Wickham") or workspace', f'require(game.ServerStorage.World:Clone()).use("{n}") and workspace:FindFirstChild("SET_{n}")'); assert z2 != zf
        for i in range(12):
            r = s.luau(z2).strip().strip('"').splitlines()
            if r[-1].startswith("RESULT: PASS"): break
        print("  faces in one plane:", r[0][:160] if i else "none", "after", i, "passes", "" if r[-1].startswith("RESULT: PASS") else "\n".join(r[1:8]), flush=True); s.timeout = 55
s.close()
