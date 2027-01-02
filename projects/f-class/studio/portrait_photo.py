"""The real Dad, Mom and Toby photographed before a dark cloth, for the painting in the parents' house -> out/f-class/pics/photo.png. Then portrait_paint.py turns it into the painting."""
import sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
(V / "out/f-class/pics").mkdir(parents=True, exist_ok=True); s = None; kit = (V / "projects/f-class/studio/setkit.luau").read_text(encoding="utf8")
CODE = 'for _,x in workspace:GetChildren() do if x.Name=="ZP_" then x:Destroy() end end\n' + kit + '''
K = Instance.new("Folder") K.Name = "ZP_" K.Parent = workspace O = V(3600, 300, 4000)
B("Cloth", -14, 14, -6, 14, -5, -4.5, C(52, 70, 84), MT.SmoothPlastic)
local d, m, t = stand("Dad", -1.75, -.6, 190, "@DAD@"), stand("Mom", 1.75, -.6, 170, "@MOM@"), stand("Toby", 0, .9, 180, "@TOBY@")
light("SpotLight", "K1", -7, 9, 9, 1.7, 30, C(255, 236, 206), true, 60, V(0, 3.5, 0)) light("PointLight", "K2", 6, 5, 7, .35, 16, C(190, 210, 235), false)
local L = game.Lighting L.ClockTime = 0 L.Brightness = 0 L.Ambient = C(74, 72, 76) L.OutdoorAmbient = L.Ambient L.ExposureCompensation = .1
local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = 30 c.CFrame = CFrame.lookAt(O + V(0, 4.6, 14), O + V(0, 3.75, 0)) c.Focus = CF(O + V(0, 3.75, 0)) return tostring(c.ViewportSize)'''.replace("@DAD@", sys.argv[1]).replace("@MOM@", sys.argv[2]).replace("@TOBY@", sys.argv[3])
SWEEP = 'for _,x in workspace:GetChildren() do if x.Name=="ZP_" then x:Destroy() end end return 1'
for k in range(5):                                                             # Studio sometimes drops the link: fresh link, whole photo again
    try:
        s = find("f-class"); s.timeout = 14; print(s.luau(CODE), flush=True); time.sleep(3); (V / "out/f-class/pics/photo.png").write_bytes(s.capture("photo")); s.luau(SWEEP); s.close(); print("photo ok"); break
    except Exception as e:
        print("again:", type(e).__name__, str(e)[-120:], flush=True)
        try: s and s.close()
        except Exception: pass
else: sys.exit("no photo")
