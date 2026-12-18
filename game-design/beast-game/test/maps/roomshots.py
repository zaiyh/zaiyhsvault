"""python roomshots.py <map> [n]: n rooms seen from a high corner, 4 across -> <map>_rooms.jpg"""
import sys, json, random, math
from ue import *
from PIL import Image
K = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
d = json.load(open(f"stops/{K}.json")); H = random.Random(2).sample(d["houses"], n); tr = []
for x, y, hw, hh in H:
    cx, cy = d["cx"] + x, d["cy"] + y; px, py = cx - hw + 50, cy - hh + 50
    tr.append({"translation": {"x": px, "y": py, "z": 520}, "rotation": {"pitch": -32, "yaw": math.degrees(math.atan2(cy - py, cx - px)), "roll": 0}, "scale3D": {"x": 1, "y": 1, "z": 1}})
_, im = t(RENDER, "RenderLevelPOVs", {"transforms": tr, "render": {"resolution": 384, "fOV": 90}})
sh = Image.new("RGB", (1536, 384 * math.ceil(n / 4))); [sh.paste(i.resize((384, 384)), (384 * (k % 4), 384 * (k // 4))) for k, i in enumerate(im)]; sh.save(f"{K}_rooms.jpg", quality=80)
