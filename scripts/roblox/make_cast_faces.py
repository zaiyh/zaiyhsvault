"""Every character their own face (zaiyh: "we want every character to have a different face"; the Blender engine had
one Face Kit 2 picture per expression, so a smile was the same smile on everyone).
A cast entry's "faceLook" reshapes the kit faces for that character and adds marks of their own:
  eye: [size, gap px, down px]   mouth: [width, height, down px]   brows: "thin" | "thick" | "arch" | "none"
  browColor (default the hair colour), freckles, blush, lashes, glasses, moustache, goatee (true / a colour)
A string faceLook reuses another cast key's look (mum_flour: "mum"). Crowd members get looks crowd0..7.
Writes assets/roblox/faces/looks/<project>_<key>/<face>[__open|__blink].png (git-ignored; render_all runs this first).
  python scripts/roblox/make_cast_faces.py projects/<name>"""
import json, os, random, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from make_kit_faces import FACES, PARTS
from make_anim_faces import OPEN

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LOOKS = os.path.join(ROOT, "assets", "roblox", "faces", "looks")
ANGRY = {"angryFrown", "angryTalk", "fuming", "determined", "stern", "sternTalk", "suspicious", "smug", "deadpan", "mischief"}
SAD = {"worried", "heartbroken", "gloomy", "nervous", "holdingTears", "touched", "sweatSmile", "pout", "squeeze",
       "panicked", "terrified", "awkward", "embarrassed"}
UP = {"surprised", "shocked", "hollowShock", "starstruck", "excited", "hopeful", "inLove"}

def part(p): return Image.open(os.path.join(PARTS, p + ".png")).convert("RGBA").resize((256, 256), Image.LANCZOS)

def scaled(im, sx, sy, dx, dy):
    """im scaled about its inked centre, then moved"""
    a = np.array(im)[..., 3]; ys, xs = np.where(a > 40)
    if not len(xs): return im
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    # PIL's affine maps output -> input
    return im.transform(im.size, Image.AFFINE, (1 / sx, 0, cx - (cx + dx) / sx, 0, 1 / sy, cy - (cy + dy) / sy), Image.BICUBIC)

def eyes_layer(name, size, gap, down):
    im = part(name).transform((256, 256), Image.AFFINE, (1, 0, 0, 0, 1, -14))   # as make_kit_faces: 14 px lower
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    for side, (x0, x1) in ((-1, (0, 128)), (1, (128, 256))):   # each eye on its own: size about itself, then apart
        half = Image.new("RGBA", im.size, (0, 0, 0, 0)); half.paste(im.crop((x0, 0, x1, 256)), (x0, 0))
        out.alpha_composite(scaled(half, size, size, side * gap / 2, down))
    return out

def box(im):
    ys, xs = np.where(np.array(im)[..., 3] > 40)
    return (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else None

def eye_boxes(im):
    return [b for b in (box(Image.fromarray(np.where(np.arange(256)[None, :, None] < 128, np.array(im), 0).astype(np.uint8))),
                        box(Image.fromarray(np.where(np.arange(256)[None, :, None] >= 128, np.array(im), 0).astype(np.uint8)))) if b]

def hexa(c, a=255): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (a,)

def marks(img, face, eyes_name, eyes, mouth, L, hair):
    d = ImageDraw.Draw(img, "RGBA"); boxes = eye_boxes(eyes); mb = box(mouth)
    bc = hexa(L.get("browColor") or hair or "#2a1e18")
    if L.get("blush"):
        for b in boxes: cx = (b[0] + b[2]) / 2; d.ellipse((cx - 17, b[3] + 8, cx + 17, b[3] + 22), fill=(240, 110, 120, 80))
    if L.get("freckles"):
        for b in boxes:
            cx = (b[0] + b[2]) / 2
            for ox, oy in ((-10, 12), (0, 17), (10, 12), (-4, 24), (7, 24)): d.ellipse((cx + ox - 2, b[3] + oy - 2, cx + ox + 2, b[3] + oy + 2), fill=(120, 60, 35, 170))
    if L.get("lashes") and face not in ("sleep", "eyesClosedTalk"):
        for b, s in zip(boxes, (-1, 1)):
            x = b[0] if s < 0 else b[2]
            for k in range(3): d.line((x - s * k * 5, b[1] + 2, x + s * (6 - k * 2), b[1] - 6 + k), fill=(20, 15, 15, 255), width=3)
    style = L.get("brows", "thin")
    if style != "none" and part(eyes_name).getbbox() and box(part(eyes_name))[1] > 50:   # parts with their own brows keep them
        w = {"thin": 4, "arch": 5, "thick": 8}.get(style, 5)
        tilt = 7 if face in ANGRY else -7 if face in SAD else 0; lift = 8 if face in UP else 0
        for b, s in zip(boxes, (-1, 1)):
            inner, outer = (b[2], b[0]) if s < 0 else (b[0], b[2])
            y = b[1] - 12 - lift
            if style == "arch": d.arc((min(inner, outer) - 2, y - 2, max(inner, outer) + 2, y + 14), 200, 340, fill=bc, width=w)
            else: d.line((outer, y, inner, y + tilt), fill=bc, width=w)
    if L.get("glasses"):
        for b in boxes:
            cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2; r = max(b[2] - b[0], b[3] - b[1]) / 2 + 9
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(40, 35, 30, 255), width=4)
        if len(boxes) == 2: d.line((boxes[0][2] + 6, (boxes[0][1] + boxes[0][3]) / 2, boxes[1][0] - 6, (boxes[1][1] + boxes[1][3]) / 2), fill=(40, 35, 30, 255), width=4)
    if mb and L.get("moustache"):
        c = hexa(L["moustache"] if isinstance(L["moustache"], str) else hair or "#3a2a20"); cx = (mb[0] + mb[2]) / 2
        d.rounded_rectangle((cx - 30, mb[1] - 16, cx + 30, mb[1] - 3), 6, fill=c)
    if mb and L.get("goatee"):
        c = hexa(L["goatee"] if isinstance(L["goatee"], str) else hair or "#3a2a20"); cx = (mb[0] + mb[2]) / 2
        d.rounded_rectangle((cx - 11, mb[3] + 5, cx + 11, mb[3] + 22), 5, fill=c)

def build(name, L, hair):
    out = os.path.join(LOOKS, name); os.makedirs(out, exist_ok=True)
    e, m = L.get("eye", [1, 0, 0]), L.get("mouth", [1, 1, 0])
    for face, (eyes, mouth) in FACES.items():
        for var, en, mn in (("", eyes, mouth), ("__open", eyes, OPEN.get(mouth, "Ohmygod2")), ("__blink", "Closed2", mouth)):
            el = eyes_layer(en, *e); ml = scaled(part(mn), m[0], m[1], 0, m[2])
            img = Image.alpha_composite(ml, el); marks(img, face, eyes, el, ml, L, hair)
            img.save(os.path.join(out, face + var + ".png"))

def crowd_look(k):
    r = random.Random(k)
    return {"eye": [r.uniform(0.85, 1.15), r.uniform(-8, 12), r.uniform(-6, 6)], "mouth": [r.uniform(0.8, 1.2), r.uniform(0.9, 1.1), r.uniform(-4, 6)],
            "brows": r.choice(["thin", "thick", "arch", "none"]), "browColor": r.choice(["#2a1e18", "#4a2e22", "#6b4a2a", "#1a1a1a"]),
            "freckles": r.random() < 0.25, "blush": r.random() < 0.3, "lashes": r.random() < 0.3, "glasses": r.random() < 0.2,
            "moustache": r.random() < 0.15}

def main(proj):
    cast = json.load(open(os.path.join(proj, "cast.json"))); p = os.path.basename(os.path.normpath(proj)); n = 0
    for key, c in cast.items():
        L = c.get("faceLook")
        if isinstance(L, str): L = cast[L].get("faceLook")
        if not isinstance(L, dict): continue
        hair = ((c.get("hair") or {}).get("roblox") or [{}])[0].get("color")
        build(f"{p}_{key}", L, hair); n += 1
    for k in range(8): build(f"crowd{k}", crowd_look(k), None)
    print(n, "cast looks + 8 crowd looks ->", LOOKS)

if __name__ == "__main__":
    main(sys.argv[1])
