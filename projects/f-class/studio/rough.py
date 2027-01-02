"""Rough-cut stills (STOP 2): one real Studio picture per shot card, staged by rough_shots.luau with the staging code of place_views.luau.
  rough.py s1 s2 ...        -> out/f-class/rough_stills/<shot>.jpg (540x960) and _sheet.jpg of these shots        (which window: STUDIO_PLACE)
The upright middle of the viewport is cut out (about 584x1038): since the 2027-01 update Studio drops a rolled lens after a moment. tilt = degrees turned afterwards. Only one script may talk to Studio at a time."""
import io, os, re, sys, time; from pathlib import Path
D = Path(__file__).resolve().parent; V = D.parents[2]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps; from push import find
O = V / "out/f-class/rough_stills"; O.mkdir(parents=True, exist_ok=True); rd = lambda f: (D / f).read_text(encoding="utf8")
head, rest = rd("place_views.luau").split("local VIEWS = {", 1); tail = rest.split('local v = VIEWS["@SET@"]["@VIEW@"]', 1)[1]; SH = rd("rough_shots.luau")
SET = dict(re.findall(r'^S\.(s\d+) = \{ set = "(\w+)"', SH, re.M)); s, done, bad = None, [], []
last = None
for n in sys.argv[1:]:
    if n not in SET: bad.append(f"{n}: not staged"); continue
    for k in range(3):
        try:
            if s is None: s = find("f-class"); s.timeout = 15
            tilt = s.luau((head + SH + f"\nlocal v = S.{n}" + tail.rsplit("return #o:GetChildren()", 1)[0] + " if v.run then v.run(o, O) end local L_ = game:GetService(\"Lighting\") L_.ExposureCompensation = (W.EXP0 or L_.ExposureCompensation) + (TUNE[\"@SET@\"] or 0) LOOK(\"@SET@\", v, o, O) return v.tilt or 0").replace("@SET@", SET[n])); time.sleep(3 if SET[n] != last or k else 1.3)
            im = Image.open(io.BytesIO(s.capture("rough"))).convert("RGB"); w = im.height * 9 // 16; assert im.width >= w, f"viewport {im.size} too narrow"; last = SET[n]; break
        except Exception as e:
            err = f"{type(e).__name__} {str(e)[-170:]}"
            try: s and s.close()
            except Exception: pass
            s = None
    else: bad.append(f"{n}: {err}"); continue
    im = im.crop(((im.width - w) // 2, 0, (im.width + w) // 2, im.height)); tilt = float(str(tilt).strip() or 0)
    if tilt: q = abs(tilt) * .01745; k = 1 + 1.8 * q; a, b = im.size; im = im.resize((int(a * k), int(b * k)), Image.LANCZOS).rotate(tilt, Image.BICUBIC); im = im.crop(((im.width - a) // 2, (im.height - b) // 2, (im.width - a) // 2 + a, (im.height - b) // 2 + b))
    if re.search(rf"^S\.{n} = .*memory = true", SH, re.M):                     # a memory: one honey hue, only real red stays
        h, sa, _ = im.convert("HSV").split(); red = Image.merge("L", [Image.eval(h, lambda x: 255 if x < 9 or x > 246 else 0)]); red = ImageChops.multiply(red, Image.eval(sa, lambda x: 255 if x > 165 else 0)).filter(ImageFilter.GaussianBlur(2))
        im = Image.composite(im, ImageOps.colorize(im.convert("L"), (30, 16, 8), (255, 236, 196), (196, 134, 72)), red)
    im = im.resize((540, 960), Image.LANCZOS); im.save(O / f"{n}.jpg", quality=92); done.append((n, im))
if s: s.close()
if done:
    c = min(7, len(done)); S = Image.new("RGB", (c * 270, -(-len(done) // c) * 480))
    for i, (n, im) in enumerate(done): im = im.resize((270, 480)); ImageDraw.Draw(im).text((8, 6), n, fill=(255, 0, 0)); S.paste(im, (i % c * 270, i // c * 480))
    S.save(O / f"_sheet{'_b' if os.environ.get('STUDIO_PLACE', '').endswith('-b') else ''}.jpg", quality=88)
print(len(done), "shot,", len(bad), "failed", *bad, sep="\n" if bad else " ")
