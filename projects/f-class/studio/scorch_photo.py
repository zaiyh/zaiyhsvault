"""The real Toby in four poses before a green cloth, for the burn marks on the yard wall -> out/f-class/pics/scorch_photo.png. Then scorch_paint.py"""
import sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]; from push import find
kit = (V / "projects/f-class/studio/setkit.luau").read_text(encoding="utf8"); SWEEP = 'for _,x in workspace:GetChildren() do if x.Name=="ZP_" then x:Destroy() end end return 1'
CODE = 'for _,x in workspace:GetChildren() do if x.Name=="ZP_" then x:Destroy() end end\n' + kit + '''
K = Instance.new("Folder") K.Name = "ZP_" K.Parent = workspace O = V(3600, 300, 4000) B("Cloth", -40, 40, -20, 30, -6, -5.5, C(0, 220, 0), MT.SmoothPlastic)
local POSE = { { ["Right Shoulder"] = 116, ["Left Shoulder"] = -122, ["Right Hip"] = 16, ["Left Hip"] = -16 }, { ["Right Shoulder"] = 75, ["Left Shoulder"] = -35, ["Right Hip"] = 48, ["Left Hip"] = -14, roll = -14 }, { ["Right Shoulder"] = 118, ["Left Shoulder"] = -118, ["Right Hip"] = 30, ["Left Hip"] = -42, roll = 168 }, { ["Right Shoulder"] = 128, ["Left Shoulder"] = -60, ["Right Hip"] = 8, ["Left Hip"] = -44, roll = 24 } }
local names = {} for i, P in POSE do local r = who("Toby", -9.9 + (i - 1) * 6.6, 3, 0, 180, "hopeful") for _, m in r:GetDescendants() do if m:IsA("Motor6D") then if i == 1 then table.insert(names, m.Name) end local a = P[m.Name] if a then m.C0 = CF(m.C0.Position) * A(0, 0, rad(a)) * m.C0.Rotation end end end if P.roll then r.HumanoidRootPart.CFrame *= A(0, 0, rad(P.roll)) end end
local L = game.Lighting L.ClockTime = 0 L.Brightness = 0 L.Ambient = C(230, 230, 230) L.OutdoorAmbient = L.Ambient L.ExposureCompensation = 0 for _, x in L:GetChildren() do if x:IsA("PostEffect") then x.Enabled = false end end
local c = workspace.CurrentCamera c.CameraType = Enum.CameraType.Scriptable c.FieldOfView = 15 c.CFrame = CFrame.lookAt(O + V(0, 3, 56), O + V(0, 3, 0)) c.Focus = CF(O + V(0, 3, 0)) return table.concat(names, ", ")'''
for k in range(5):
    try: s = find("f-class"); s.timeout = 14; print(s.luau(CODE), flush=True); time.sleep(3); (V / "out/f-class/pics/scorch_photo.png").write_bytes(s.capture("photo")); s.luau(SWEEP); s.close(); print("photo ok"); break
    except Exception as e:
        print("again:", type(e).__name__, str(e)[-160:], flush=True)
        try: s and s.close()
        except Exception: pass
else: sys.exit("no photo")
