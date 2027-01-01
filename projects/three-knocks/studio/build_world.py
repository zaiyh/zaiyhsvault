"""Makes the plain cast and the four sets in this video's own Studio, kept in ServerStorage.   build_world.py [CAST] [HOME] [PORCH] [ROOMS] [CLASS] [PARK] [SHOP] [PHOTO] [OTHER]   (none = all). Run from the vault root."""
import sys; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = Path(__file__).resolve().parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
rd = lambda f: (D / f).read_text(encoding="utf8"); s = find("three-knocks"); s.timeout = 55; want = sys.argv[1:] or ["CAST", "HOME", "PORCH", "ROOMS", "CLASS", "PARK", "SHOP", "PHOTO", "OTHER"]
for n in ("Strong", "Faces", "Rig", "World"): s.luau(f'local S=game.ServerStorage if not S:FindFirstChild("Worlds") then local f=Instance.new("Folder") f.Name="Worlds" f.Parent=S end local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{rd(n + ".luau")}]=====] m.Parent=S return 1')
# the cast's shoes: free store models, put into the open Studio place (not on the computer) when they are missing
def store(i, n):
    if s.luau(f'local S=game.ServerStorage if not S:FindFirstChild("Store") then local f=Instance.new("Folder") f.Name="Store" f.Parent=S end local m=S.Store:FindFirstChild("{i}") if m and not m:GetAttribute("Straight") and ("{i}"):sub(1,1)~="J" then m:Destroy() m=nil end return tostring(m~=nil)').strip().strip('"') == "true": return
    if i[0] == "J":   # a coat from the avatar catalog
        print("store", n, s.luau(f'local m=game:GetService("InsertService"):LoadAsset({i[1:]}) m.Name="{i}" for _,x in m:GetDescendants() do if x:IsA("LuaSourceContainer") then x:Destroy() elseif x:IsA("BasePart") then x.Anchored=true end end m.Parent=game.ServerStorage.Store return #m:GetDescendants()'), flush=True); return
    s.luau('if _G.HOLD then _G.HOLD:Disconnect() _G.HOLD=nil end local c=workspace.CurrentCamera c.CameraType=Enum.CameraType.Fixed c.CFrame=CFrame.new(0,500,0) _G.B={} for _,x in workspace:GetChildren() do _G.B[x]=1 end return 1')   # Studio turns an inserted model the way the camera looks: always the same way, or lamps and clocks stand crooked after a restart
    s.call("insert_asset", {"assetId": i, "assetName": n, "assetType": "Model", "datamodel_type": "Edit"})
    print("store", n, s.luau(f'local m=Instance.new("Model") m.Name="{i}" m:SetAttribute("Straight",true) for _,x in workspace:GetChildren() do if not _G.B[x] and not x:IsA("Terrain") and not x:IsA("Camera") then x.Parent=m end end for _,x in m:GetDescendants() do if x:IsA("LuaSourceContainer") or x:IsA("Sound") then x:Destroy() elseif x:IsA("BasePart") then x.Anchored=true end end m.Parent=game.ServerStorage.Store return #m:GetDescendants()'), flush=True)
if "CAST" in want:
    s.timeout = 170; store("8924757886", "Sneakers"); store("113368060863372", "Boot"); s.luau('local b=game.ServerStorage.Store:FindFirstChild("BootShaft") if b then b:Destroy() end return 1'); print(s.luau(rd("cast.luau")), flush=True); s.timeout = 55
HOUSE = {"5398624477": "can", "11324928349": "street lamp", "14176164328": "wall lantern", "10298928014": "lamp shade", "130330677724044": "jar shelf", "J94716746126775": "coat", "113368060863372": "boot", "8174229353": "bush", "2953179150": "bare tree", "13044963069": "clock"}   # the finished house's free store models; the shots use the bag and the tree too
if {"HOME", "PORCH", "CAST"} & set(want):
    s.timeout = 170
    for i, n in HOUSE.items(): store(i, n)
    print("store trash bag", s.luau(rd("bag.luau")), flush=True); print("store wet crown", s.luau(rd("crown.luau")), flush=True); print("store shadow hair", s.luau(rd("shadowhair.luau")), flush=True); print("store mat wrap", s.luau(rd("matwrap.luau")), flush=True)
    s.timeout = 120
PLACE = {"ROOMS": {"11312820132": "bookshelf"}, "SHOP": {}, "PHOTO": {}, "CLASS": {"11312820132": "bookshelf", "17633595556": "globe"}, "OTHER": {"11443693510": "coat stand", "J94716746126775": "coat", "113368060863372": "boot"}, "PARK": {"14886003734": "pine", "128707014921507": "oak", "8174229353": "bush"}}
for i, n in {"11312820132": "bookshelf", "8174229353": "bush"}.items(): store(i, n)   # used by dress.luau in every place
for w in set(PLACE) & set(want):
    s.timeout = 170
    for i, n in PLACE[w].items(): store(i, n)
    if w == "ROOMS": print("store bedding", s.luau(rd("bedding.luau")), flush=True)
    if w == "PARK": print("store grass", s.luau(rd("grass.luau")), flush=True)
for n in want:
    if n == "CAST": continue
    print(n, s.luau(f'_G.SET="{n}"\n' + rd("setkit.luau") + "\n" + (rd("housekit.luau") + "\n" if n in ("HOME", "PORCH") else rd("housekit.luau").split("-- HELPERS END")[0] + "\n" + rd("placekit.luau") + "\n" if n in PLACE else "") + rd(n.lower() + "_ref.luau") + "\n" + rd("dress.luau") + f'\nfor _,p in {{SS.Worlds,workspace}} do local o=p:FindFirstChild("SET_{n}") if o then o:Destroy() end end W.save(K) K.Parent=SS.Worlds return #K:GetChildren().." parts"'), flush=True)
s.close()
