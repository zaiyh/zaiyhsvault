"""Hair try-on for the acting test's boy: tryhair.py <id> <id> ...  -> out/anim-test/hair.jpg. "find <words>" lists catalog names. Never touches SS.Outfits (the film's cast)."""
import io, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "projects/pie/studio"), str(V / "library/mesh"), str(V / "scripts/roblox")]
from PIL import Image; from push import find
s = find("pie"); s.timeout = 90
SWAP = '''local function swap(r, id) local a = game:GetService("InsertService"):LoadAsset(id):GetChildren()[1] local H = a.Handle local k, hs = r:GetScale(), 1.24
 for _, x in r:GetChildren() do if x:IsA("Accessory") and x.Name:find("Handle1Accessory") then x:Destroy() end end for _, x in a:GetDescendants() do if x:IsA("JointInstance") or x:IsA("LuaSourceContainer") then x:Destroy() end end H.Anchored = false H.CanCollide = false H.Massless = true
 local ha = H:FindFirstChildOfClass("Attachment") local ba = ha and r.Head:FindFirstChild(ha.Name) local w = Instance.new("Weld") w.Part0 = r.Head w.Part1 = H local q = k * hs
 local sm = H:FindFirstChildOfClass("SpecialMesh") local c0 = ba and CFrame.new(ba.CFrame.Position / k) * ba.CFrame.Rotation * ha.CFrame:Inverse() or CFrame.new(0, .5, 0) * a.AttachmentPoint:Inverse() if sm then sm.Scale *= q sm.Offset *= q else H.Size *= q end w.C0 = c0.Rotation + c0.Position * q w.Parent = H a.Name = "BoyHair" a.Parent = r return a, ba and "seat ok" or "no seat" end '''
try:
    if sys.argv[1] == "find":
        for kw in sys.argv[2:]: print("##", kw, "\n" + s.luau(f'local p=CatalogSearchParams.new() p.SearchKeyword="{kw}" p.AssetTypes={{Enum.AvatarAssetType.HairAccessory}} local o={{}} for i,x in game:GetService("AvatarEditorService"):SearchCatalog(p):GetCurrentPage() do if i<=16 then o[#o+1]=x.Id.." "..x.Name end end return table.concat(o,"; ")'))
    else:
        ids = ",".join(sys.argv[1:])
        print(s.luau(SWAP + '''local f = workspace:FindFirstChild("HairTry") if f then f:Destroy() end f = Instance.new("Folder") f.Name = "HairTry" f.Parent = workspace local F = require(game.ServerStorage.Faces:Clone()) local out = {}
 local b = Instance.new("Part") b.Anchored = true b.Size = Vector3.new(90, 40, 1) b.Position = Vector3.new(600, 5, -994) b.Color = Color3.fromRGB(196, 206, 200) b.Material = Enum.Material.SmoothPlastic b.Parent = f local L = {''' + ids + '''}
 for i, id in L do for row = 0, 1 do local r = game.ServerStorage.Outfits.Boy:Clone() r.Parent = f local ok, e, n = pcall(swap, r, id) if row == 0 then out[#out + 1] = id .. " " .. tostring(ok and n or e) end r.HumanoidRootPart.CFrame = CFrame.new(600 + (i - (#L + 1) / 2) * 3.3, 8 - row * 4.4, -985 + row) * CFrame.Angles(0, math.rad(row == 0 and 180 or 215), 0) F.set(r, row == 0 and "terror" or "sad") end end
 local G = game.Lighting G.ClockTime = 12 G.GeographicLatitude = 20 G.Brightness = 1.8 G.Ambient = Color3.fromRGB(120, 120, 126) G.OutdoorAmbient = G.Ambient G.ExposureCompensation = 0 local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = 30 c.CFrame = CFrame.lookAt(Vector3.new(600, 7.6, -965), Vector3.new(600, 7.6, -985)) c.Focus = CFrame.new(600, 7.6, -985) return table.concat(out, "; ")'''))
        time.sleep(4); s.capture(); im = Image.open(io.BytesIO(s.capture())).convert("RGB"); im.save(V / "out/anim-test/hair.jpg", quality=92); print(im.size); s.luau('workspace.HairTry:Destroy() return 1')
finally: s.close()
