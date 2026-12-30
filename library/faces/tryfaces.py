"""Look at faces on real heads: tryfaces.py <hair id, or several with commas, 0 = as he is> <face> <face> ...  -> out/anim-test/faces_try.jpg (each face from the front, and turned 30 degrees below). Uses the open pie Studio, saves nothing there."""
import io, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(V / "projects/pie/studio"), str(V / "library/mesh"), str(V / "scripts/roblox")]
from PIL import Image, ImageDraw; from push import find; from scenes import src
SWAP = (V / "library/actions/acting-test/tryhair.py").read_text(encoding="utf8").split("SWAP = '''")[1].split("'''")[0]; hair, names = sys.argv[1].split(","), sys.argv[2:]; hair = (hair * len(names))[:len(names)] if len(hair) == 1 else hair; names = (names * len(hair))[:len(hair)]; R = []
s = find("pie"); s.timeout = 90; put = lambda n, t: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{t}]=====] m.Parent=S return 1')
try:
    put("Faces", src("Faces")); put("Strong", (V / "library/faces/Strong.luau").read_text(encoding="utf8"))
    for a in range(0, len(names), 6):
        N = names[a:a + 6]; q = ",".join(f'"{n}"' for n in N); H = hair[a:a + 6]
        s.luau(SWAP + f'''local f = workspace:FindFirstChild("HairTry") if f then f:Destroy() end f = Instance.new("Folder") f.Name = "HairTry" f.Parent = workspace local F = require(game.ServerStorage.Faces:Clone()) require(game.ServerStorage.Strong:Clone()).add(F)
 local b = Instance.new("Part") b.Anchored = true b.Size = Vector3.new(90, 60, 1) b.Position = Vector3.new(600, 5, -994) b.Color = Color3.fromRGB(120, 140, 150) b.Material = Enum.Material.SmoothPlastic b.Parent = f local L, HR = {{{q}}}, {{{','.join(H)}}}
 for i, n in L do for row = 0, 1 do local r = game.ServerStorage.Outfits.Boy:Clone() r.Parent = f if HR[i] ~= 0 then pcall(swap, r, HR[i]) end F.add(r, {{ up = -.03 }}) F.set(r, n) r.HumanoidRootPart.CFrame = CFrame.new(600 + (i - 3.5) * 2.3, 7.2 - row * 2.55, -985 + row * 2.4) * CFrame.Angles(0, math.rad(row == 0 and 180 or 210), 0) for _, x in r:GetChildren() do if x.Name:find("Arm") or x.Name:find("Leg") then x:Destroy() end end end end
 local G = game.Lighting G.ClockTime = 14 G.GeographicLatitude = 60 G.Brightness = 1.2 G.Ambient = Color3.fromRGB(170, 168, 165) G.OutdoorAmbient = G.Ambient G.ExposureCompensation = 0 for _, x in G:GetChildren() do if x:IsA("ColorCorrectionEffect") or x:IsA("BloomEffect") then x:SetAttribute("Was", x.Enabled) x.Enabled = false end end local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = 24 c.CFrame = CFrame.lookAt(Vector3.new(600, 7.3, -968), Vector3.new(600, 7.3, -985)) c.Focus = CFrame.new(600, 7.3, -985) return 1''')
        time.sleep(2.5); s.capture(); im = Image.open(io.BytesIO(s.capture())).convert("RGB"); d = ImageDraw.Draw(im)
        for i, n in enumerate(N): d.text((im.width / 2 + (i - 2.5) * 2.3 * im.height / 7.23, 12), n if len(set(hair)) == 1 else H[i], fill=(255, 255, 0), font_size=26, anchor="ma")
        R.append(im)
    S = Image.new("RGB", (R[0].width, R[0].height * len(R))); [S.paste(x, (0, i * R[0].height)) for i, x in enumerate(R)]; S.save(V / "out/anim-test/faces_try.jpg", quality=92); print(S.size)
finally:
    try: s.luau('local f=workspace:FindFirstChild("HairTry") if f then f:Destroy() end for _,x in game.Lighting:GetChildren() do if x:GetAttribute("Was")~=nil then x.Enabled=x:GetAttribute("Was") x:SetAttribute("Was",nil) end end return 1')
    finally: s.close()
