"""Fast look at many frames in one connection: look.py <sheet> s6 s7:0.2 s10:0.9 ...  (shot, and how far through it; default 0.5)
Ungraded, 6 across, shot name on each. The module is pushed once and kept loaded; errors are printed with the shot's name."""
import io, os, re, sys, time
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from frames import mod, keep, back
from studio_mcp import Studio
from PIL import Image, ImageDraw
body = open(os.path.join(here, "AllShots.lua"), encoding="utf-8").read(); C = [float(x) for x in re.search(r"CUTS = 30, \{ (.*?) \}", body).group(1).split(",")]
s = Studio(studio_id=os.environ["REC_STUDIO"], timeout=90); ims = []; kept = False; W = int(os.environ.get("W", 330))
try:
    s.luau('for _, n in {"MSAll","MSMoods"} do local o = game.ServerStorage:FindFirstChild(n); if o then o:Destroy() end end; return 1')
    mod(s, "MSMoods", os.path.join(here, "MSMoods.lua")); mod(s, "MSAll", os.path.join(here, "AllShots.lua")); s.luau(keep); kept = True; s.luau("pcall(function() game:GetService('Selection'):Set({}) end) return 1")
    for a in sys.argv[2:]:
        k, u = (a[1:].split(":") + ["0.5"])[:2]; k = int(k); f = int((C[k - 1] + (C[k] - C[k - 1]) * float(u)) * 30 + 0.5)
        r = s.luau(f"local ok, e = pcall(function() return require(game.ServerStorage.MSAll).frame({f}) end); return (ok and 'ok ' or 'ERR ') .. tostring(e)")
        if "ERR" in r: print(a, r[:300]); continue
        time.sleep(0.3); im = Image.open(io.BytesIO(s.capture())).convert("RGB").rotate(90, expand=True); w = int(im.height * 9 / 16); x = (im.width - w) // 2; im = im.crop((x, 0, x + w, im.height))
        box = im.convert("L").point(lambda p: 255 if p > 6 else 0).getbbox(); im = im.crop(box) if box and box[3] - box[1] > 200 else im; im = im.resize((W, W * 16 // 9)); ImageDraw.Draw(im).text((6, 4), a, fill=(255, 255, 0)); ims.append(im)
finally:
    try:
        if kept: s.luau("pcall(function() require(game.ServerStorage.MSAll).finish() end) return 1"); s.luau(back)
    finally: s.close()
if ims:
    c = min(6, len(ims)); sh = Image.new("RGB", ((W + 4) * c, (W * 16 // 9 + 4) * -(-len(ims) // c)), "white")
    for k, i in enumerate(ims): sh.paste(i, ((k % c) * (W + 4), (k // c) * (W * 16 // 9 + 4)))
    sh.save(f"out/memory-shop/peek/{sys.argv[1]}.jpg", quality=84); print(sys.argv[1], sh.size)
