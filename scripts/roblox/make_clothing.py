"""Our own clothing in the Roblox classic-clothing style (zaiyh, 2026-12-09: "plain, but it also looks detailed"):
flat colour with a fabric grain, soft shading toward the edges, fold creases, seams, stitches, hems and small details,
drawn into Roblox's 585x559 Shirt/Pants template so r6.clothed() wears them like real catalog clothing.
  python scripts/roblox/make_clothing.py <outfits.json> <out dir>
outfits.json: {"<name>": {"shirt": {"kind": "sweater", "color": "#7a2e2e", ...}, "pants": {"kind": "jeans", ...}}}
Shirt kinds: tee, sweater, hoodie, suit, buttonup, coat (collar, buttons, badge, belt). Any shirt: dust (flour/snow
colour on the shoulders). Pants kinds: jeans, slacks; pants: tape (silver bands round the boots). Options per kind are read below.
Writes <out dir>/<name>_shirt.png and <name>_pants.png."""
import sys, os, json
import numpy as np
from PIL import Image

W, H = 585, 559
# (x, y, w, h) in template pixels, y from the top. Limb sides: o = outer, i = inner (toward the body).
TORSO = {"F": (231, 74, 128, 128), "B": (427, 74, 128, 128), "R": (165, 74, 64, 128), "L": (361, 74, 64, 128),
         "U": (231, 8, 128, 64), "D": (231, 204, 128, 64)}
LIMB = {"R": {"F": (217, 355), "o": (151, 355), "B": (85, 355), "i": (19, 355), "U": (217, 289), "D": (217, 485)},
        "L": {"F": (308, 355), "o": (374, 355), "B": (440, 355), "i": (506, 355), "U": (308, 289), "D": (308, 485)}}

def rgb(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)

class Face:
    """One side of a part: colour (h, w, 3), alpha; u right, v DOWN, both 0..1."""
    def __init__(s, w, h, col, seed):
        s.w, s.h = w, h; s.c = np.zeros((h, w, 3), np.float32) + rgb(col); s.a = np.ones((h, w), np.float32)
        y, x = np.mgrid[0:h, 0:w].astype(np.float32); s.u, s.v = (x + 0.5) / w, (y + 0.5) / h
        s.px = 1.0 / max(w, h); s.rng = np.random.default_rng(seed)
    def mul(s, f): s.c *= np.asarray(f, np.float32)[..., None] if np.ndim(f) == 2 else f; return s
    def fill(s, m, col): s.c[m] = rgb(col); return s
    def line(s, x0, y0, x1, y1, th, k):
        """soft crease: multiply by k (<1 darker, >1 lighter) along a segment, fading over th"""
        dx, dy = (x1 - x0) * s.w, (y1 - y0) * s.h; t = np.clip(((s.u - x0) * s.w * dx + (s.v - y0) * s.h * dy) / (dx * dx + dy * dy + 1e-9), 0, 1)
        d = np.hypot((s.u - x0 - t * (x1 - x0)) * s.w, (s.v - y0 - t * (y1 - y0)) * s.h) / (th * max(s.w, s.h))
        return s.mul(1 + (k - 1) * np.exp(-d * d))

def grain(f, kind):
    n = f.rng.normal(0, 1, (f.h, f.w)).astype(np.float32)
    if kind == "denim":     # diagonal twill + slub
        g = 0.88 + 0.12 * np.sin((f.u * f.w + f.v * f.h) * 1.6) + 0.06 * n
        g *= 1 + 0.06 * np.sin(f.v * f.h * 0.15 + f.rng.uniform(0, 6))
    elif kind == "knit":    # columns of little Vs
        col = np.abs((f.u * f.w / 4) % 1 - 0.5) * 2; row = (f.v * f.h / 3) % 1
        g = 0.86 + 0.14 * (np.abs(col - row) < 0.35) + 0.035 * n
    elif kind == "wool": g = 1 + 0.04 * n + 0.03 * np.sin(f.v * f.h * 2.2)
    else: g = 1 + 0.05 * n  # cotton
    f.mul(g)

def shade(f, strength=0.3, top=0.0):
    """Roblox shaded clothing: lighter middle, darker edges; `top` darkens the top (under a collar or a belt)"""
    e = np.minimum(np.minimum(f.u, 1 - f.u) * f.w, np.minimum(f.v, 1 - f.v) * f.h) / (0.22 * min(f.w, f.h))
    f.mul(1 - strength * (1 - np.clip(e, 0, 1)) ** 2)
    if top: f.mul(1 - top * np.exp(-f.v * 14))

def dust(f, col, seed, reach):
    """flour or snow dusted from above: speckles thick at the top, thinning down over `reach` (0..1)"""
    r = np.random.default_rng(seed); m = r.random(f.a.shape) < 0.3 * np.exp(-f.v / reach)
    f.c[m] = f.c[m] * 0.3 + rgb(col) * 0.7

def stitch(f, x0, y0, x1, y1, col, dash=4):
    """a dashed stitch line, 1 px"""
    n = int(max(abs(x1 - x0) * f.w, abs(y1 - y0) * f.h))
    for k in range(0, n, dash * 2):
        for j in range(dash):
            t = min(1, (k + j) / max(n, 1)); x, y = int((x0 + (x1 - x0) * t) * (f.w - 1)), int((y0 + (y1 - y0) * t) * (f.h - 1))
            f.c[y, x] = rgb(col)

def rib(f, v0, v1, k=0.82):
    """a ribbed band (cuff, hem, collar) between v0 and v1"""
    m = (f.v >= v0) & (f.v <= v1); r = 0.9 + 0.1 * ((f.u * f.w / 3) % 1 < 0.5)
    f.c[m] *= (r * k)[m][..., None]

def dark(h, k=0.6): return "#%02x%02x%02x" % tuple(int(c * 255 * k) for c in rgb(h))

# ------------------------------------------------------------------ shirts
def shirt(spec, seed=1):
    kind, col = spec["kind"], spec["color"]; c2 = spec.get("color2", "#f2f0ea"); fab = {"sweater": "knit", "suit": "wool", "coat": "wool"}.get(kind, "cotton")
    img = np.zeros((H, W, 4), np.float32)
    def put(face, x, y): img[y:y + face.h, x:x + face.w, :3] = np.clip(face.c, 0, 1); img[y:y + face.h, x:x + face.w, 3] = face.a
    for k, (x, y, w, h) in TORSO.items():
        f = Face(w, h, col, seed + hash(k) % 97); grain(f, fab)
        if k == "F":
            if kind in ("tee", "sweater"):
                f.line(0.5, -0.02, 0.5, -0.02, 0.17, 0.78)                                           # neckline shadow
                if kind == "sweater": rib(f, 0, 0.05); rib(f, 0.9, 1)
                if "band" in spec:                                                                     # a knit chest band
                    b = (f.v > 0.3) & (f.v < 0.42); f.fill(b, spec["band"])
                    f.fill(b & (np.abs((f.u * 8) % 1 - 0.5) + np.abs((f.v - 0.36) * 18) < 0.5), c2)
            if kind == "hoodie":
                f.line(0.25, 0, 0.5, 0.2, 0.025, 0.7); f.line(0.75, 0, 0.5, 0.2, 0.025, 0.7)            # hood edges
                for xx in (0.43, 0.57): f.fill((np.abs(f.u - xx) < 0.012) & (f.v > 0.18) & (f.v < 0.45), c2)   # drawstrings
                p = (f.u > 0.22) & (f.u < 0.78) & (f.v > 0.56) & (f.v < 0.84); f.c[p] *= 0.93          # pocket
                f.line(0.22, 0.56, 0.78, 0.56, 0.012, 0.75); rib(f, 0.9, 1)
            if kind in ("suit", "buttonup"):
                inner = spec.get("shirt", "#f4f2ee") if kind == "suit" else col
                v = (f.v < 0.62) & (np.abs(f.u - 0.5) < 0.2 * (0.62 - f.v) / 0.62 + 0.015) if kind == "suit" else np.zeros_like(f.a, bool)
                f.c[v] = rgb(inner) * (1 - 0.05 * np.abs(f.u[v] - 0.5) * 6)[..., None]
                if kind == "suit":
                    tie = v & (np.abs(f.u - 0.5) < 0.03 + 0.03 * f.v) & (f.v > 0.06); f.fill(tie, spec.get("tie", "#7a1e24"))
                    f.fill(v & (np.abs(f.u - 0.5) < 0.045) & (f.v < 0.07), spec.get("tie", "#7a1e24"))
                    for s in (-1, 1): f.line(0.5 + s * 0.215, 0.0, 0.5 + s * 0.02, 0.62, 0.012, 0.72)  # lapel edges
                    for yy in (0.7, 0.85): f.fill(np.hypot(f.u - 0.47, f.v - yy) < 0.025, dark(col, 0.5))
                    f.line(0.62, 0.74, 0.82, 0.74, 0.01, 0.75); f.line(0.12, 0.74, 0.32, 0.74, 0.01, 0.75)  # pocket flaps
                else:
                    f.line(0.5, 0, 0.5, 1, 0.01, 0.8)
                    for yy in np.arange(0.15, 0.95, 0.17): f.fill(np.hypot(f.u - 0.53, f.v - yy) < 0.018, c2)
                    for s in (-1, 1): f.line(0.5, 0.0, 0.5 + s * 0.17, 0.09, 0.02, 0.75)               # collar points
                    f.line(0.18, 0.2, 0.36, 0.2, 0.01, 0.8); stitch(f, 0.18, 0.37, 0.36, 0.37, dark(col, 0.75))
            if kind == "coat":   # winter wool coat: wide collar, double row of buttons, flap pockets, optional badge
                f.fill((f.v < 0.16) & (np.abs(f.u - 0.5) < 0.42 - f.v), spec.get("collar", dark(col, 0.8)))
                f.line(0.5, 0.0, 0.5, 1, 0.012, 0.7)
                for xx in (0.38, 0.62):
                    for yy in (0.3, 0.5, 0.7): f.fill(np.hypot(f.u - xx, f.v - yy) < 0.028, spec.get("buttons", dark(col, 0.45)))
                for xx in (0.2, 0.8): f.line(xx - 0.12, 0.8, xx + 0.12, 0.8, 0.014, 0.7); f.c[(np.abs(f.u - xx) < 0.12) & (f.v > 0.8) & (f.v < 0.95)] *= 0.94
                if "badge" in spec: f.fill((np.abs(f.u - 0.22) + np.abs(f.v - 0.3) * 0.8) < 0.07, spec["badge"])
                if "belt" in spec: f.fill(np.abs(f.v - 0.62) < 0.035, spec["belt"])
            if kind == "tee": stitch(f, 0, 0.95, 1, 0.95, dark(col, 0.75))
            for s in (-1, 1): f.line(0.5 + s * 0.5, 0.12, 0.5 + s * 0.3, 0.32, 0.03, 0.85)              # folds under the arms
            f.line(0.32, 0.78, 0.45, 0.88, 0.025, 0.85); f.line(0.66, 0.8, 0.55, 0.9, 0.025, 0.85)
            for s in (-1, 1): f.line(0.5 + s * 0.42, 0.02, 0.5 + s * 0.12, 0.45, 0.03, 0.9)            # pulls from the shoulders
        if k == "B":
            if kind == "hoodie": f.line(0.2, 0.0, 0.5, 0.28, 0.03, 0.8); f.line(0.8, 0.0, 0.5, 0.28, 0.03, 0.8)
            if kind == "suit": f.line(0.5, 0.55, 0.5, 1, 0.008, 0.75)                                  # vent
            if kind == "sweater": rib(f, 0, 0.05); rib(f, 0.9, 1)
            if kind == "hoodie": rib(f, 0.9, 1)
        if k in ("R", "L"): stitch(f, 0.5, 0, 0.5, 1, dark(col, 0.78))
        shade(f, 0.3 if k in "FB" else 0.36, top=0.1 if k in "FB" else 0)
        if spec.get("dust"): dust(f, spec["dust"], seed + hash(k) % 97, 0.1 if k != "U" else 1)
        put(f, x, y)
    sleeve = spec.get("sleeve", 0.42 if kind == "tee" else 1.0)
    for side, faces in LIMB.items():
        for k, (x, y) in faces.items():
            w, h = 64, (64 if k in "UD" else 128)
            f = Face(w, h, col, seed + hash(side + k) % 97); grain(f, fab)
            if k not in "UD":
                if sleeve < 1: f.a[f.v > sleeve] = 0
                cuff = min(sleeve, 1) - 0.08
                if kind in ("sweater", "hoodie") and sleeve >= 1: rib(f, 0.88, 1)
                if kind == "coat": f.fill(f.v > 0.86, spec.get("collar", dark(col, 0.8))); f.line(0, 0.86, 1, 0.86, 0.01, 0.7)   # turned-back cuff
                if kind == "suit": f.fill(f.v > 0.93, spec.get("shirt", "#f4f2ee")); f.line(0, 0.92, 1, 0.92, 0.01, 0.7)
                if kind in ("tee",): stitch(f, 0, cuff + 0.03, 1, cuff + 0.03, dark(col, 0.75))
                if k in ("F", "i"): f.line(0.15, 0.48, 0.85, 0.56, 0.025, 0.82); f.line(0.3, 0.6, 0.7, 0.63, 0.018, 0.88)   # elbow creases
                if k == "o": stitch(f, 0.5, 0, 0.5, sleeve, dark(col, 0.78))
                f.line(0.0, 0.03, 1.0, 0.03, 0.03, 0.82)                                               # shoulder seam
                shade(f, 0.34, top=0.12)
                if spec.get("dust"): dust(f, spec["dust"], seed + hash(side + k) % 97, 0.07)
            elif k == "U" and spec.get("dust"): shade(f, 0.2); dust(f, spec["dust"], seed + hash(side) % 97, 1)
            elif k == "D":
                if sleeve < 1: f.a[:] = 0
                else: f.mul(0.8)
            else: shade(f, 0.2)
            put(f, x, y)
    return img

# ------------------------------------------------------------------ pants
def pants(spec, seed=2):
    kind, col = spec["kind"], spec["color"]; shoe = spec.get("shoes", "#2a2624"); sole = spec.get("sole", "#e8e4dc")
    fab = "denim" if kind == "jeans" else "wool"; stitchc = spec.get("stitch", "#c8902a" if kind == "jeans" else dark(col, 0.7))
    img = np.zeros((H, W, 4), np.float32)
    def put(face, x, y): img[y:y + face.h, x:x + face.w, :3] = np.clip(face.c, 0, 1); img[y:y + face.h, x:x + face.w, 3] = face.a
    for k, (x, y, w, h) in TORSO.items():   # the hips under the shirt: only the belt line shows below a short shirt
        f = Face(w, h, col, seed + 5); grain(f, fab)
        if k in "FBRL":
            f.a[f.v < 0.8] = 0; f.fill(f.v > 0.86, spec.get("belt", "#2a1e16"))
            if k == "F": f.fill((f.v > 0.86) & (np.abs(f.u - 0.5) < 0.06), "#c8a040")
        elif k == "U": f.a[:] = 0
        put(f, x, y)
    top = {"sneaker": 0.86, "boot": 0.8, "shoe": 0.88}.get(spec.get("shoeStyle", "shoe"), 0.86)
    for side, faces in LIMB.items():
        for k, (x, y) in faces.items():
            w, h = 64, (64 if k in "UD" else 128)
            f = Face(w, h, col, seed + hash(side + k) % 97); grain(f, fab)
            if k not in "UD":
                if kind == "jeans" and k == "F":
                    ox = 0.0 if side == "R" else 1.0                                                   # pocket on the outer edge (R leg: u=0)
                    f.line(abs(ox - 0.5), 0.0, abs(ox - 0.0), 0.26, 0.012, 0.7); stitch(f, abs(ox - 0.58), 0.0, abs(ox - 0.0), 0.33, stitchc)
                    f.line(abs(ox - 1.0), 0.05, abs(ox - 0.75), 0.25, 0.04, 0.82)                       # crotch fold
                    f.mul(1 + 0.08 * np.exp(-((f.u - 0.5) / 0.25) ** 2 - ((f.v - 0.35) / 0.2) ** 2))    # worn lighter on the thigh
                if kind == "jeans" and k == "B":
                    p =(np.abs(f.u - 0.5) < 0.3) & (f.v > 0.08) & (f.v < 0.3); stitch(f, 0.2, 0.08, 0.2, 0.3, stitchc); stitch(f, 0.8, 0.08, 0.8, 0.3, stitchc)
                    stitch(f, 0.2, 0.3, 0.8, 0.3, stitchc); f.c[p] *= 0.96
                if kind == "slacks" and k in "FB": f.line(0.5, 0.02, 0.5, top, 0.012, 1.12); f.line(0.53, 0.02, 0.53, top, 0.01, 0.85)   # pressed crease
                if k == "o": stitch(f, 0.5, 0, 0.5, top, stitchc)
                if k in "Fi": f.line(0.2, 0.55, 0.8, 0.58, 0.025, 0.86)                                # knee crease
                f.mul(1 - 0.12 * np.exp(-((f.v - top) / 0.05) ** 2))                                   # bunching over the shoe
                f.line(0.15, 0.25, 0.4, 0.35, 0.03, 0.88); f.line(0.6, 0.72, 0.85, 0.78, 0.025, 0.88)   # leg folds
                shade(f, 0.32, top=0.12)
                s = f.v > top; f.fill(s, shoe); f.c[s] *= (0.85 + 0.15 * (1 - (f.v[s] - top) / (1 - top)))[..., None]
                f.fill(f.v > 0.965, sole)
                if k == "F" and spec.get("shoeStyle", "shoe") == "sneaker":
                    for yy in (top + 0.03, top + 0.06): f.fill((np.abs(f.v - yy) < 0.006) & (np.abs(f.u - 0.5) < 0.18), sole)
                if spec.get("tape"):   # boots held together with silver tape, wrapped round every side
                    for yy in (top + 0.035, top + 0.085):
                        b = np.abs(f.v - yy) < 0.016; f.fill(b, spec["tape"]); f.c[b] *= (0.85 + 0.25 * f.rng.random(f.a.shape))[b][..., None]
            elif k == "D": f.fill(np.ones_like(f.a, bool), sole)
            else: shade(f, 0.2)
            put(f, x, y)
    return img

def save(img, path): Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8), "RGBA").save(path)

if __name__ == "__main__":
    outfits = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    for n, o in outfits.items():
        if "shirt" in o: save(shirt(o["shirt"]), os.path.join(out, f"{n}_shirt.png"))
        if "pants" in o: save(pants(o["pants"]), os.path.join(out, f"{n}_pants.png"))
        print("made", n)
    a = shirt({"kind": "tee", "color": "#3a6ea5"}); assert a.shape == (H, W, 4) and a[74:202, 231:359, 3].min() == 1   # torso front is covered
