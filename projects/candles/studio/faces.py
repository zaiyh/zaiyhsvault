"""Candles: the boy's faces Class Photo has no copy of, drawn on the same source face with its own tools.
faces.py -> assets/roblox/talkfaces/candles/Boy_*.png + preview.jpg ; faces.py --upload -> ids.json (REC_STUDIO)"""
import importlib.util, os, sys
from PIL import Image, ImageDraw, ImageFilter
def mod(n, p): q = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(q); q.loader.exec_module(m); return m
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")); D = os.path.join(R, "assets/roblox/talkfaces/candles"); os.makedirs(D, exist_ok=True)
F = mod("cp_faces", os.path.join(R, "projects/class-photo/studio/faces.py")); K = F.K
F.KID.update({"grin": (((20, 6), (20, 6)), 0, 0, "grin"), "unsure": (((16, 0), (16, 0)), 0, 0, "smile"), "puff": (((20, -6), (20, -6)), 0, 0, "o")})
_mouth = F.mouth
def mouth(im, kind, x, y, lip, k=1.0):
    if kind != "grin": return _mouth(im, kind, x, y, lip, k)
    t, b = F.bez([(x - 40, y - 10), (x - 20, y + 1), (x + 20, y + 1), (x + 40, y - 10)]), F.bez([(x - 40, y - 10), (x - 32, y + 38), (x + 32, y + 38), (x + 40, y - 10)]); pts = [(p[0] * K, p[1] * K) for p in list(t) + list(b[::-1])]
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255); e = Image.new("RGB", im.size, (84, 28, 34)); d = ImageDraw.Draw(e); d.rectangle([(x - 40) * K, (y - 14) * K, (x + 40) * K, (y + 6) * K], fill=(250, 248, 242)); d.ellipse([(x - 20) * K, (y + 12) * K, (x + 20) * K, (y + 36) * K], fill=(206, 98, 98))
    im.paste(e, (0, 0), m); d = ImageDraw.Draw(im); F.brush(d, t, 4, 6, 4, lip); F.brush(d, b, 4, 6, 4, lip)
F.mouth = mouth
def puff():                                                         # cheeks full of air: eyes squeezed shut, two round red cheeks, a tiny mouth
    im = F.kid("puff").resize((512 * K,) * 2, Image.LANCZOS); X = lambda s, x: 260.5 + s * x
    for s in (-1, 1): F.erase(im, (min(X(s, 14), X(s, 150)), 236, max(X(s, 14), X(s, 150)), 350), F.SKIN, 14)
    g = Image.new("L", im.size, 0); q = ImageDraw.Draw(g)
    for s in (-1, 1): q.ellipse([(X(s, 78) - 46) * K, 318 * K, (X(s, 78) + 46) * K, 398 * K], fill=150)
    im.paste((226, 112, 100), (0, 0), g.filter(ImageFilter.GaussianBlur(12 * K))); d = ImageDraw.Draw(im)
    for s in (-1, 1): F.brush(d, F.bez([(X(s, 30), 300), (X(s, 54), 322), (X(s, 86), 322), (X(s, 112), 296)]), 5, 10, 6, F.INK); F.brush(d, F.bez([(X(s, 34), 344), (X(s, 40), 362), (X(s, 44), 372), (X(s, 40), 388)]), 2, 5, 2, F.INK)
    return im.resize((1024, 1024), Image.LANCZOS)
def arcs(d, X, y, w, h, t, ink):                                    # laughing eyes: two arches
    for s in (-1, 1): F.brush(d, F.bez([(X(s) - w, y), (X(s) - w * .5, y - h), (X(s) + w * .5, y - h), (X(s) + w, y)]), t * .5, t, t * .5, ink)
def laugh():
    im = Image.open(os.path.join(R, "assets/roblox/talkfaces/memory-shop/QOldMan_calm.png")).convert("RGB").resize((512 * K,) * 2, Image.LANCZOS); sk = im.getpixel((256 * K, 200 * K))
    d = ImageDraw.Draw(im); [d.rectangle([a * K, 226 * K, b * K, 322 * K], fill=sk) for a, b in ((98, 222), (290, 414))]; d.rectangle([200 * K, 392 * K, 312 * K, 424 * K], fill=sk)
    arcs(d, lambda s: 256 + s * 96, 284, 46, 46, 11, (42, 30, 32)); mouth(im, "grin", 256, 398, (70, 44, 38), 1.0); return im.resize((1024, 1024), Image.LANCZOS)
def baby():
    im = F.kid("grin").resize((512 * K,) * 2, Image.LANCZOS); X = lambda s, x: 260.5 + s * x
    for s in (-1, 1): F.erase(im, (min(X(s, 14), X(s, 150)), 180, max(X(s, 14), X(s, 150)), 352), F.SKIN, 14)
    arcs(ImageDraw.Draw(im), lambda s: 260.5 + s * 74, 318, 34, 44, 13, F.INK); return im.resize((1024, 1024), Image.LANCZOS)
if __name__ == "__main__":
    N = ("grin", "unsure", "puff")
    if "--upload" in sys.argv: mod("raffle_faces", os.path.join(R, "projects/raffle/studio/faces.py")).send(D, [f"Boy_{n}" for n in N] + ["Old_laugh", "Baby_laugh"]); sys.exit()
    S = Image.new("RGB", (900, 230))
    for i, n in enumerate(N): im = puff() if n == "puff" else F.kid(n); im.save(os.path.join(D, f"Boy_{n}.png"), optimize=True); S.paste(im.crop((140, 320, 900, 920)).resize((296, 226)), (i * 300, 0))
    S.save(os.path.join(D, "preview.jpg"), quality=90); laugh().save(os.path.join(D, "Old_laugh.png"), optimize=True); baby().save(os.path.join(D, "Baby_laugh.png"), optimize=True); print("drawn")
