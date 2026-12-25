"""Quick look at a set: move the Edit camera, apply a mood, grab the viewport, save a half-size JPG.
usage: peek.py <name> <mood> <ex,ey,ez> <tx,ty,tz> [fov] [roll]   (coords are offsets from the set origin 52000,0,0)
Not a recorder: no polish, no gate. Only for me to see whether the build is right before real stills."""
import sys, io, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts", "roblox"))
from studio_mcp import Studio
from PIL import Image
name, mood, e, t = sys.argv[1:5]
fov = sys.argv[5] if len(sys.argv) > 5 else "50"; roll = sys.argv[6] if len(sys.argv) > 6 else "0"
moods = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "SLMoods.lua"), encoding="utf-8").read()
code = f"""
local Moods = (function() {moods} end)()
Moods.apply("{mood}")
local O = Vector3.new(52000, 0, 0)
local cam = workspace.CurrentCamera
cam.CameraType = Enum.CameraType.Scriptable
cam.FieldOfView = {fov}
cam.CFrame = CFrame.lookAt(O + Vector3.new({e}), O + Vector3.new({t})) * CFrame.Angles(0, 0, math.rad({roll}))
return "ok"
"""
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=120)
try:
    print(s.luau(code)); time.sleep(1.2)
    im = Image.open(io.BytesIO(s.capture())).convert("RGB")
    if roll == "90": im = im.rotate(90, expand=True)
    if roll == "-90": im = im.rotate(-90, expand=True)
    im.thumbnail((900, 900)); out = f"out/streetlight/peek/{name}.jpg"; im.save(out, quality=82); print(out, im.size)
finally:
    s.close()
