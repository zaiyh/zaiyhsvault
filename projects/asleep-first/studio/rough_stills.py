"""Rough-cut stills: one real Studio picture per shot, from the shot's own camera.   rough_stills.py s1:.6 s2:.55 ...   -> out/asleep-first/rough_stills/<shot>.jpg (540x960) and _sheet.jpg of these shots
The lens is rolled 90 degrees for the picture, so the tall frame fills the wide viewport (about 1.8 times the detail of a crop). One shot after another: going back to an earlier scene file needs a new run."""
import io, math, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from PIL import Image, ImageDraw; from push import find; from scenes import MODS, SCENES, src
O = V / "out/asleep-first/rough_stills"; O.mkdir(parents=True, exist_ok=True); s = find("asleep-first"); s.timeout = 30; I = []
for n in MODS: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{src(n)}]=====] m.Parent=S return 1')
s.luau("_G.P={} for _,n in {" + ",".join(f"'{n}'" for n in SCENES) + "} do local m=require(game.ServerStorage[n]:Clone()) m.build() for k in m.frames do _G.P[k]=m end end return 1")
try:
    for x in sys.argv[1:]:
        n, t = x.split(":")
        s.luau(f'_G.P["{n}"].pose("{n}",{t}) local c=workspace.CurrentCamera c.FieldOfView=math.deg(2*math.atan(math.tan(math.rad(c.FieldOfView/2))*9/16)) local f=c.CFrame*CFrame.Angles(0,0,math.rad(90)) c.CFrame=f c.Focus=f*CFrame.new(0,0,-8) return 1'); time.sleep(1.5)
        s.luau('pcall(function() for _, x in game.CoreGui.DraggerUI:GetDescendants() do pcall(function() x.Visible = false end) end end) return 1')   # the Select tool's guide lines
        im = Image.open(io.BytesIO(s.capture())).convert("RGB"); w = im.height * 16 // 9; assert im.width >= w, f"viewport {im.size} is too narrow"
        im = im.crop(((im.width - w) // 2, 0, (im.width + w) // 2, im.height)).rotate(90, expand=True).resize((540, 960), Image.LANCZOS); im.save(O / f"{n}.jpg", quality=92); I.append((n, im)); print(n, flush=True)
finally: s.luau('pcall(function() for _, x in game.CoreGui.DraggerUI:GetDescendants() do pcall(function() x.Visible = true end) end end) return 1'); s.close()
c = min(6, len(I)); S = Image.new("RGB", (c * 360, -(-len(I) // c) * 640))
for i, (n, im) in enumerate(I): im = im.resize((360, 640)); ImageDraw.Draw(im).text((8, 6), n, fill=(255, 0, 0)); S.paste(im, (i % c * 360, i // c * 640))
S.save(O / "_sheet.jpg", quality=88)
