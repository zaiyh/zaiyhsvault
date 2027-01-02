"""Rough-cut stills: one real Studio picture per shot, from the shot's own camera, and how big each person is in it.   rough_stills.py [--test] s1:.6 s2:.55 ...
-> out/asleep-first/rough_stills/<shot>.jpg (540x960), and _sheet.jpg of this run. --test puts everything in out/asleep-first/look/ instead (for trying: s1:0 s1:.6 s1:1.1).
The lens is rolled 90 degrees for the picture, so the tall frame fills the wide viewport. Sizes are measured on the body (feet to top of the head), in % of the frame's height; a seated or lying person is given as if standing."""
import io, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from PIL import Image, ImageDraw; from push import find; from scenes import MODS, SCENES, ROWS, src
a = sys.argv[1:]; test = "--test" in a; a = [x for x in a if x != "--test"]; O = V / "out/asleep-first" / ("look" if test else "rough_stills"); O.mkdir(parents=True, exist_ok=True); s = find("asleep-first"); s.timeout = 40; I = []; CARD = {r[0]: r[3] for r in ROWS}
for n in MODS: s.luau(f'local S=game.ServerStorage local m=S:FindFirstChild("{n}") if m then m:Destroy() end m=Instance.new("ModuleScript") m.Name="{n}" m.Source=[=====[{src(n)}]=====] m.Parent=S return 1')
s.luau("_G.P={} for _,n in {" + ",".join(f"'{n}'" for n in SCENES) + "} do local m=require(game.ServerStorage[n]:Clone()) m.build() for k in m.frames do _G.P[k]=m end end return 1")
def again(f):   # Studio's connection drops for some seconds now and then (2027-01-01): open a new one and ask again
    global s
    for k in range(4):
        try: return f()
        except Exception as e: err = e; print('reconnecting:', str(e)[:80], flush=True); s.close(); time.sleep(8); s = find("asleep-first"); s.timeout = 40
    raise err
SIZE = '''local c=workspace.CurrentCamera local cf,h,out=c.CFrame,2*math.tan(math.rad(c.FieldOfView/2)),{} for _,r in workspace.Actors:GetChildren() do local q=cf:PointToObjectSpace(r.HumanoidRootPart.Position) local d=-q.Z if d>.5 then local k=r:GetScale() local x=q.X/d/h/(9/16) local y=q.Y/d/h if math.abs(x)<.55 and math.abs(y)<.62 then out[#out+1]=string.format("%s %.0f%% (%.2f)",r.Name,100*5.3*k/d/h,5.4/d/h) end end end return table.concat(out,", ")'''
try:
    for x in a:
        n, t = x.split(":"); z = again(lambda: s.luau(f'_G.P["{n}"].pose("{n}",{t}) local z=(function() {SIZE} end)() local c=workspace.CurrentCamera c.FieldOfView=math.deg(2*math.atan(math.tan(math.rad(c.FieldOfView/2))*9/16)) local f=c.CFrame*CFrame.Angles(0,0,math.rad(90)) local v=c.FieldOfView if _G.HOLD then _G.HOLD:Disconnect() end _G.HOLD=game:GetService("RunService").RenderStepped:Connect(function() c.CameraType=Enum.CameraType.Scriptable c.FieldOfView=v c.CFrame=f c.Focus=f*CFrame.new(0,0,-8) pcall(function() for _, x in game.CoreGui.DraggerUI:GetDescendants() do pcall(function() x.Visible = false end) end end) end) return z')); time.sleep(.6)   # this Studio falls back to Fixed and strips the roll unless the camera is held every frame
        im = Image.open(io.BytesIO(again(lambda: s.capture()))).convert("RGB"); w = im.height * 16 // 9; assert im.width >= w, f"viewport {im.size} is too narrow"
        im = im.crop(((im.width - w) // 2, 0, (im.width + w) // 2, im.height)).rotate(90, expand=True).resize((540, 960), Image.LANCZOS); im.save(O / (f"{n}_{t}.jpg" if test else f"{n}.jpg"), quality=92); I.append((x if test else n, im)); print(n, CARD[n], "|", z, flush=True)
finally: s.luau('if _G.HOLD then _G.HOLD:Disconnect() end pcall(function() for _, x in game.CoreGui.DraggerUI:GetDescendants() do pcall(function() x.Visible = true end) end end) return 1'); s.close()
c = min(6, len(I)); S = Image.new("RGB", (c * 360, -(-len(I) // c) * 640))
for i, (n, im) in enumerate(I): im = im.resize((360, 640)); ImageDraw.Draw(im).text((8, 6), n, fill=(255, 0, 0)); S.paste(im, (i % c * 360, i // c * 640))
S.save(O / "_sheet.jpg", quality=88)
