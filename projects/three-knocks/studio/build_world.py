"""Makes the plain cast and the four sets in this video's own Studio, kept in ServerStorage.   build_world.py [CAST] [HOME] [PORCH] [ROOMS] [CLASS] [PARK] [SHOP] [PHOTO] [OTHER]   (none = all). Run from the vault root."""
import sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = Path(__file__).resolve().parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
rd = lambda f: (D / f).read_text(encoding="utf8"); s = find("three-knocks"); s.timeout = 55; want = sys.argv[1:] or ["CAST", "HOME", "PORCH", "ROOMS", "CLASS", "PARK", "SHOP", "PHOTO", "OTHER"]
for n in ("Strong", "Faces", "Rig", "World"): s.luau(f'local S=game.ServerStorage if not S:FindFirstChild("Worlds") then local f=Instance.new("Folder") f.Name="Worlds" f.Parent=S end local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(n + ".luau")}]=====] m.Parent=S return 1')
# the cast's shoes: free store models, put into the open Studio place (not on the computer) when they are missing
def store(i, n):
    if s.luau(f'local S=game.ServerStorage if not S:FindFirstChild("Store") then local f=Instance.new("Folder") f.Name="Store" f.Parent=S end return tostring(S.Store:FindFirstChild("{i}")~=nil)').strip().strip('"') == "true": return
    s.luau('_G.B={} for _,x in workspace:GetChildren() do _G.B[x]=1 end return 1'); s.call("insert_asset", {"assetId": i, "assetName": n, "assetType": "Model", "datamodel_type": "Edit"})
    print("store", n, s.luau(f'local m=Instance.new("Model") m.Name="{i}" for _,x in workspace:GetChildren() do if not _G.B[x] and not x:IsA("Terrain") and not x:IsA("Camera") then x.Parent=m end end for _,x in m:GetDescendants() do if x:IsA("LuaSourceContainer") or x:IsA("Sound") then x:Destroy() elseif x:IsA("BasePart") then x.Anchored=true end end m.Parent=game.ServerStorage.Store return #m:GetDescendants()'), flush=True)
if "CAST" in want:
    s.timeout = 170; store("8924757886", "Sneakers"); store("113368060863372", "Boot"); s.luau('local b=game.ServerStorage.Store:FindFirstChild("BootShaft") if b then b:Destroy() end return 1'); print(s.luau(rd("cast.luau")), flush=True); s.timeout = 55
for n in want:
    if n == "CAST": continue
    print(n, s.luau(f'_G.SET="{n}"\n' + rd("setkit.luau") + "\n" + rd(n.lower() + "_ref.luau") + f'\nfor _,p in {{SS.Worlds,workspace}} do local o=p:FindFirstChild("SET_{n}") if o then o:Destroy() end end W.save(K) K.Parent=SS.Worlds return #K:GetChildren().." parts"'), flush=True)
s.close()
