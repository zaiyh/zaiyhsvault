"""Build stills for One More Second: apply a mood, put the Studio camera somewhere, save a PNG to out/oms_stills/.
usage: python projects/one-more-second/studio/snap.py <mood> <name>=<x,y,z>:<tx,ty,tz>[:fov] [more shots...] [--abs]
Positions are relative to the set origin given by env OMS_ORIGIN "x,y,z" (default 0,0,0); --abs ignores it.
Half-size copies (960 wide) are written next to the full ones as <name>_h.jpg for looking at."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, "..", "..", ".."))
sys.path.insert(0, os.path.join(root, "scripts", "roblox"))
from studio_mcp import Studio
from PIL import Image
import io
mood, shots = sys.argv[1], [a for a in sys.argv[2:] if a != "--abs"]
ox, oy, oz = (0, 0, 0) if "--abs" in sys.argv else [float(v) for v in os.environ.get("OMS_ORIGIN", "0,0,0").split(",")]
moods = open(os.path.join(here, "OMSMoods.lua"), encoding="utf-8").read()
out = os.path.join(root, "out", "oms_stills"); os.makedirs(out, exist_ok=True)
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=120)
try:
    s.luau("local Moods = (function()\n%s\nend)()\nMoods.apply('%s')\nreturn 1" % (moods, mood))
    for a in shots:
        name, spec = a.split("=", 1); parts = spec.split(":")
        p = [float(v) for v in parts[0].split(",")]; t = [float(v) for v in parts[1].split(",")]; fov = float(parts[2]) if len(parts) > 2 else 40
        s.luau("local c = workspace.CurrentCamera; c.CameraType = Enum.CameraType.Scriptable; c.FieldOfView = %f; "
               "c.CFrame = CFrame.lookAt(Vector3.new(%f, %f, %f), Vector3.new(%f, %f, %f)); task.wait(0.8); return 1"
               % (fov, p[0] + ox, p[1] + oy, p[2] + oz, t[0] + ox, t[1] + oy, t[2] + oz))
        png = s.capture(name); open(os.path.join(out, name + ".png"), "wb").write(png)
        im = Image.open(io.BytesIO(png)).convert("RGB"); im.thumbnail((960, 960)); im.save(os.path.join(out, name + "_h.jpg"), quality=85)
        print("saved", name)
    s.luau("workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed; return 1")
finally:
    s.close()
