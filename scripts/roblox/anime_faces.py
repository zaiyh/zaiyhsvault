"""Expressive face decals in the Old Souls creator's style (his 1080p cast, 2026-12-13): big eyes with whites, black
outline, a large pupil with a highlight, sitting in the MIDDLE of the face so bangs never hide them; strong brows; a
sweat drop for worry; gritted teeth for fear. zaiyh: "he definitely uses better hair and facial expressions".

  python scripts/roblox/anime_faces.py <out_dir> [--skin 230,190,150]
Writes <emo>_<0|1|2>.png (700x700 transparent, the classic face layout): rest, talking mid, talking wide, for
happy, worried, scared, angry, plus preview.png on a skin colour. Upload with upload_image, map in Shots EMOFACE."""
import os, sys
from PIL import Image, ImageDraw

S = 4; N = 700 * S; INK = (20, 16, 16, 255); WHITE = (255, 255, 255, 255)
EL, ER, EY, MY = 248, 452, 335, 478          # eye centres x, eye y, mouth y (classic face texture layout)

def P(*v): return [int(x * S) for x in v]

def eye(d, cx, cy, w=118, h=138, pw=58, ph=74, px=0, py=8, lid=0.0, shine=True):
    d.ellipse(P(cx - w / 2 - 10, cy - h / 2 - 10, cx + w / 2 + 10, cy + h / 2 + 10), fill=INK)
    d.ellipse(P(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=WHITE)
    d.ellipse(P(cx + px - pw / 2, cy + py - ph / 2, cx + px + pw / 2, cy + py + ph / 2), fill=INK)
    if shine: d.ellipse(P(cx + px - pw / 4 - 9, cy + py - ph / 4 - 9, cx + px - pw / 4 + 9, cy + py - ph / 4 + 9), fill=WHITE)
    if lid:   # angry lid: a dark wedge over the top of the eye, slanting down toward the nose
        k = 1 if cx < 350 else -1
        d.polygon(P(cx - w / 2 - 14, cy - h / 2 - 14 + (0 if k > 0 else h * lid), cx + w / 2 + 14, cy - h / 2 - 14 + (h * lid if k > 0 else 0),
                    cx + w / 2 + 14, cy - h / 2 - 40, cx - w / 2 - 14, cy - h / 2 - 40), fill=(0, 0, 0, 0))

def brow(d, cx, y_out, y_in, t=20):
    k = 1 if cx < 350 else -1; xo, xi = cx - k * 70, cx + k * 55
    d.line(P(xo, y_out, xi, y_in), fill=INK, width=t * S, joint="curve")
    for x, y in ((xo, y_out), (xi, y_in)): d.ellipse(P(x - t / 2, y - t / 2, x + t / 2, y + t / 2), fill=INK)

def mouth(d, emo, lv):
    if emo == "happy":
        h = (40, 70, 95)[lv]; d.chord(P(350 - 70, MY - 30, 350 + 70, MY + h), 0, 180, fill=INK)
        d.chord(P(350 - 58, MY - 18, 350 + 58, MY + h - 14), 0, 180, fill=(150, 40, 46, 255))
        if lv: d.chord(P(350 - 34, MY + h - 46, 350 + 34, MY + h - 12), 180, 360, fill=(226, 104, 112, 255))
    elif emo == "worried":
        if lv == 0:
            pts = [(300 + i * 12.5, MY + (8 if i % 2 else -6)) for i in range(9)]; d.line([tuple(int(v * S) for v in p) for p in pts], fill=INK, width=12 * S, joint="curve")
        else:
            h = (0, 46, 72)[lv]; d.ellipse(P(350 - 34, MY - h / 2, 350 + 34, MY + h / 2), fill=INK); d.ellipse(P(350 - 24, MY - h / 2 + 10, 350 + 24, MY + h / 2 - 6), fill=(150, 40, 46, 255))
    elif emo == "scared":
        w, h = (110, 120, 128)[lv], (44, 58, 76)[lv]
        d.rounded_rectangle(P(350 - w / 2 - 9, MY - h / 2 - 9, 350 + w / 2 + 9, MY + h / 2 + 9), radius=18 * S, fill=INK)
        d.rounded_rectangle(P(350 - w / 2, MY - h / 2, 350 + w / 2, MY + h / 2), radius=12 * S, fill=WHITE)
        d.line(P(350 - w / 2, MY, 350 + w / 2, MY), fill=INK, width=7 * S)
        for k in (-2, -1, 0, 1, 2): d.line(P(350 + k * w / 6, MY - h / 2, 350 + k * w / 6, MY + h / 2), fill=INK, width=6 * S)
    elif emo == "angry":
        if lv == 0: d.arc(P(350 - 60, MY, 350 + 60, MY + 70), 200, 340, fill=INK, width=14 * S)
        else:
            h = (0, 50, 74)[lv]; d.chord(P(350 - 62, MY - 10, 350 + 62, MY + h * 1.4), 180, 360, fill=INK)
            d.rectangle(P(350 - 46, MY - 6 + h * 0.15, 350 + 46, MY + 4 + h * 0.15), fill=WHITE)

def sweat(d):
    x, y = 548, 240
    d.polygon(P(x, y - 46, x - 24, y + 4, x + 24, y + 4), fill=(110, 190, 240, 255)); d.ellipse(P(x - 25, y - 18, x + 25, y + 30), fill=(110, 190, 240, 255))
    d.ellipse(P(x - 12, y - 4, x - 2, y + 8), fill=WHITE)

def face(emo, lv):
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if emo == "happy":
        for cx in (EL, ER): eye(d, cx, EY, py=4); brow(d, cx, EY - 108, EY - 112, 18)
    elif emo == "worried":
        for cx in (EL, ER): eye(d, cx, EY, pw=50, ph=64, py=10); brow(d, cx, EY - 92, EY - 128)
        sweat(d)
    elif emo == "scared":
        for cx in (EL, ER): eye(d, cx, EY, w=126, h=150, pw=30, ph=40, py=0); brow(d, cx, EY - 112, EY - 136)
        sweat(d)
    elif emo == "angry":
        for cx in (EL, ER): eye(d, cx, EY + 6, h=118, pw=54, ph=62, py=10, lid=0.35); brow(d, cx, EY - 104, EY - 62, 24)
    mouth(d, emo, lv)
    return im.resize((700, 700), Image.LANCZOS)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    skin = tuple(int(x) for x in (sys.argv[sys.argv.index("--skin") + 1] if "--skin" in sys.argv else "230,190,150").split(","))
    EMOS = ("happy", "worried", "scared", "angry"); prev = Image.new("RGB", (3 * 233, len(EMOS) * 233), skin)
    for r, e in enumerate(EMOS):
        for lv in range(3):
            f = face(e, lv); f.save(os.path.join(out, f"{e}_{lv}.png"))
            t = Image.new("RGBA", (700, 700), skin + (255,)); t.alpha_composite(f); prev.paste(t.convert("RGB").resize((233, 233)), (233 * lv, 233 * r))
    prev.save(os.path.join(out, "preview.png")); print("wrote", len(EMOS) * 3, "faces to", out)
