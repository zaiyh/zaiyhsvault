"""Render Blender furniture inside UEFN from 4 sides on a floor: checks textures came through and which way the front faces."""
import sys
from ue import *
from stoplib import Stop
from PIL import Image, ImageDraw
RT = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e"; s = Stop("cal", 0, 0); Z = 30000; rows = []
fl = s._add("CalFloor", f"{RT}/Indoor/SM_In_mansion_Floor.SM_In_mansion_Floor", 0, 0, Z, 0, (4, 4, 1))
for n in sys.argv[1:]:
    a = s.fit("Cal", f"{RT}/Furniture/{n}.{n}", 0, 0, Z, None, 0)
    b = t(ACTOR, "GetActorBounds", {"actor": a})[0]; mn, mx = b["min"], b["max"]
    D = max(mx["x"] - mn["x"], mx["y"] - mn["y"], mx["z"] - mn["z"]) * 1.2 + 120; zz = Z + (mx["z"] - Z) * .5
    cx_, cy_ = (mn["x"] + mx["x"]) / 2, (mn["y"] + mx["y"]) / 2
    tr = [{"translation": {"x": cx_ + dx * D, "y": cy_ + dy * D, "z": zz + D * .4}, "rotation": {"pitch": -20, "yaw": yw, "roll": 0}, "scale3D": {"x": 1, "y": 1, "z": 1}}
          for dx, dy, yw in ((1, 0, 180), (-1, 0, 0), (0, 1, -90), (0, -1, 90))]
    _, im = t(RENDER, "RenderLevelPOVs", {"transforms": tr, "render": {"resolution": 320, "fOV": 60}})
    r = Image.new("RGB", (1280, 320)); [r.paste(i.resize((320, 320)), (320 * k, 0)) for k, i in enumerate(im)]
    d = ImageDraw.Draw(r); d.text((4, 4), n, fill=(255, 255, 0)); [d.text((320 * k + 250, 300), l, fill=(0, 255, 255)) for k, l in enumerate(("from+X", "from-X", "from+Y", "from-Y"))]
    rows.append(r); t(LEVEL, "RemoveFromScene", {"actor": a}); print(n, [round(mx[k] - mn[k]) for k in "xyz"], round(mn["z"] - Z), flush=True)
t(LEVEL, "RemoveFromScene", {"actor": fl})
sh = Image.new("RGB", (1280, 320 * len(rows))); [sh.paste(r, (0, 320 * j)) for j, r in enumerate(rows)]; sh.save("cal_furn.jpg", quality=82)
