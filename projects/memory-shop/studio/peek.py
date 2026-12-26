"""Look at Tern Bay: peek.py <name> <day|mood name> <ex,ey,ez> <tx,ty,tz> [fov] [roll]
Plan coordinates (x east, z north, y up from 0; sea south); Roblox X = -x. 'day' is the diagnostic light: flat noon,
nothing hidden. A mood name needs projects/memory-shop/studio/MSMoods.lua (not written yet on 2026-12-25).
Saves out/memory-shop/peek/<name>.jpg at half size. Not a recorder: no grade, no gate. Needs REC_STUDIO.
The first two stills zaiyh sees of the town (layout pass, beside reference frame 00008):
  peek.py layout_above day 0,520,-260 0,0,150 50
  peek.py layout_street day 0,15.5,200 0,10,60 55 90"""
import sys, io, os, time
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "..", "..", "..", "scripts", "roblox"))
from studio_mcp import Studio
from PIL import Image
name, mood, e, t = sys.argv[1:5]
fov = sys.argv[5] if len(sys.argv) > 5 else "55"; roll = sys.argv[6] if len(sys.argv) > 6 else "0"
ex, ey, ez = e.split(","); tx, ty, tz = t.split(",")
mp = os.path.join(here, "MSMoods.lua")
moods = open(mp, encoding="utf-8").read() if os.path.exists(mp) else "return { apply = function() error('MSMoods.lua is not written yet') end }"
day = """
local L, T = game.Lighting, workspace.Terrain
T.WaterWaveSize = 0.15; T.WaterWaveSpeed = 9; T.WaterTransparency = 0.3; T.WaterReflectance = 0.45
T.WaterColor = Color3.fromRGB(52, 118, 146); T.Decoration = true
L.ClockTime = 13.5; L.GeographicLatitude = 40; L.Brightness = 2.4; L.ExposureCompensation = 0
L.Ambient = Color3.fromRGB(120, 120, 124); L.OutdoorAmbient = Color3.fromRGB(150, 150, 156)
for _, c in L:GetChildren() do
  if c:IsA("ColorCorrectionEffect") then c.Brightness = 0; c.Contrast = 0; c.Saturation = 0; c.TintColor = Color3.new(1, 1, 1) end
  if c:IsA("Atmosphere") then c.Density = 0.1; c.Haze = 0; c.Color = Color3.fromRGB(200, 210, 220); c.Decay = Color3.fromRGB(200, 210, 220) end
end
"""
code = f"""
local Moods = (function() {moods} end)()
if "{mood}" == "day" then {day} else Moods.apply("{mood}") end
local O = Vector3.new(60000, 0, 0)
pcall(function() game:GetService("Selection"):Set({{}}) end)   -- a selected part draws its outline into the still
local cam = workspace.CurrentCamera
cam.CameraType = Enum.CameraType.Scriptable
cam.FieldOfView = {fov}
cam.CFrame = CFrame.lookAt(O + Vector3.new(-({ex}), {ey}, {ez}), O + Vector3.new(-({tx}), {ty}, {tz})) * CFrame.Angles(0, 0, math.rad({roll}))
return "ok"
"""
# Lighting and water are place-wide and other videos use this place: keep the values before the still, put them back after.
PROPS = """
local L, T = game:GetService("Lighting"), workspace.Terrain
local list = { { T, "T", { "WaterWaveSize", "WaterWaveSpeed", "WaterTransparency", "WaterReflectance", "WaterColor", "Decoration" } },
  { L, "L", { "ClockTime", "GeographicLatitude", "Brightness", "ExposureCompensation", "Ambient", "OutdoorAmbient" } },
  { workspace.CurrentCamera, "C", { "FieldOfView", "CFrame" } } }
for i, c in L:GetChildren() do
  if c:IsA("ColorCorrectionEffect") then table.insert(list, { c, "E" .. i, { "Brightness", "Contrast", "Saturation", "TintColor" } }) end
  if c:IsA("Atmosphere") then table.insert(list, { c, "E" .. i, { "Density", "Haze", "Color", "Decay" } }) end
  if c:IsA("PostEffect") then table.insert(list, { c, "P" .. i, { "Enabled" } }) end
  if c:IsA("BloomEffect") then table.insert(list, { c, "B" .. i, { "Intensity", "Size", "Threshold" } }) end
end
local cl = T:FindFirstChildOfClass("Clouds"); if cl then table.insert(list, { cl, "Clouds", { "Cover", "Enabled" } })
end
local SS = game:GetService("ServerStorage")
"""
KEEP = PROPS + """
if SS:FindFirstChild("MS_Keep") then return "kept already" end   -- a crashed still left the true originals here
local k = Instance.new("Configuration"); k.Name = "MS_Keep"
for _, e in list do for _, p in e[3] do k:SetAttribute(e[2] .. "_" .. p, e[1][p]) end end
k.Parent = SS; return "kept"
"""
BACK = PROPS + """
local k = SS:FindFirstChild("MS_Keep"); if not k then return "nothing kept" end
for _, e in list do for _, p in e[3] do local v = k:GetAttribute(e[2] .. "_" .. p); if v ~= nil then e[1][p] = v end end end
k:Destroy(); return "put back"
"""
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=120)
kept = False
try:
    s.luau(KEEP); kept = True
    s.luau(code); time.sleep(1.5)
    im = Image.open(io.BytesIO(s.capture())).convert("RGB")
    if roll == "90": im = im.rotate(90, expand=True)
    if roll == "-90": im = im.rotate(-90, expand=True)
    if roll in ("90", "-90"):   # portrait: crop the middle to 9:16, the video's shape
        w = int(im.height * 9 / 16); x0 = (im.width - w) // 2; im = im.crop((x0 + 18, 32, x0 + w - 18, im.height - 32))   # 18 px in: the viewport has a dark edge
    im.thumbnail((900, 900)); os.makedirs("out/memory-shop/peek", exist_ok=True)
    out = f"out/memory-shop/peek/{name}.jpg"; im.save(out, quality=82); print(out, im.size)
finally:
    try:
        if kept: print(s.luau(BACK))
    finally: s.close()
