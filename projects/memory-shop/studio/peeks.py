"""Several stills in one Studio connection (peek.py takes one and reconnects each time).
  peeks.py <sheet name> <mood> <"ex,ey,ez tx,ty,tz fov roll"> ...   plan coordinates as peek.py; saves one sheet, 2-3 across.
Same promise as peek.py: place-wide light, water and lens are kept before and put back after."""
import io, os, re, sys, time
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "peek.py"), encoding="utf-8").read()
sys.path.insert(0, os.path.join(here, "..", "..", "..", "scripts", "roblox"))
from studio_mcp import Studio
from PIL import Image
day = re.search(r'day = """(.*?)"""', src, re.S).group(1)
props = re.search(r'PROPS = """(.*?)"""', src, re.S).group(1)
keep = props + re.search(r'KEEP = PROPS \+ """(.*?)"""', src, re.S).group(1)
back = props + re.search(r'BACK = PROPS \+ """(.*?)"""', src, re.S).group(1)
name, mood, views = sys.argv[1], sys.argv[2], [v.split() for v in sys.argv[3:]]
mp = os.path.join(here, "MSMoods.lua")
light = day if mood == "day" else "local Moods = (function() " + open(mp, encoding="utf-8").read() + "\nend)()\nMoods.apply('%s')" % mood
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=60); ims = []; kept = False
try:
    s.luau(keep); kept = True; s.luau("do " + light + " end\npcall(function() game:GetService('Selection'):Set({}) end)")
    for v in views:
        e, t = v[0], v[1]; fov = v[2] if len(v) > 2 else "50"; roll = v[3] if len(v) > 3 else "0"
        (ex, ey, ez), (tx, ty, tz) = e.split(","), t.split(",")
        s.luau(f"local O = Vector3.new(60000,0,0); local c = workspace.CurrentCamera; c.CameraType = Enum.CameraType.Scriptable; c.FieldOfView = {fov}; "
               f"c.CFrame = CFrame.lookAt(O + Vector3.new(-({ex}),{ey},{ez}), O + Vector3.new(-({tx}),{ty},{tz})) * CFrame.Angles(0,0,math.rad({roll})); return 1")
        time.sleep(0.9); im = Image.open(io.BytesIO(s.capture())).convert("RGB")
        if roll == "90":
            im = im.rotate(90, expand=True); w = int(im.height * 9 / 16); x = (im.width - w) // 2; im = im.crop((x + 18, 32, x + w - 18, im.height - 32))
            box = im.convert("L").point(lambda p: 255 if p > 6 else 0).getbbox(); im = im.crop(box) if box else im   # Studio pads the picture with black
        im.thumbnail((700, 800)); ims.append(im)
finally:
    try:
        if kept: print(s.luau(back))
    finally: s.close()
cols = 2 if ims[0].width > ims[0].height else min(4, len(ims))
w, h = max(i.width for i in ims) + 6, max(i.height for i in ims) + 6
sheet = Image.new("RGB", (w * cols, h * -(-len(ims) // cols)), "white")
for k, i in enumerate(ims): sheet.paste(i, ((k % cols) * w, (k // cols) * h))
os.makedirs("out/memory-shop/peek", exist_ok=True); out = f"out/memory-shop/peek/{name}.jpg"; sheet.save(out, quality=86); print(out, sheet.size)
