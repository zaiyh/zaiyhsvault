"""Lucky Wheel face texture (2048^2) from the 6 generated prize icons.
python wheel_face.py <icon_sheet.png> <out.png>
Wedge K centred at K*45 deg clockwise from the top (pointer). Order MUST match WheelPrizes in monster_lab_game.verse
and WEDGES in lucky_wheel.py.
"""
import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

SHEET, OUT = sys.argv[1], sys.argv[2]
S = 2048
C = S // 2
# (icon index in the 3x2 sheet, line1, line2, colour top, colour bottom)
# Order = WheelNames in monster_lab_game.verse (zaiyh 2026-12-20: free rebirth, fusion, mutation added).
# Icons 6-8 are the store icons (ui/store_icons): Rebirth, Fuse, WaveToxic (stands for a mutation).
WEDGES = [
    (0, "x2", "5 MIN", (150, 60, 235), (70, 20, 140)),
    (5, "CASH", "BAG", (40, 200, 90), (10, 110, 50)),
    (1, "x2", "10 MIN", (255, 140, 30), (190, 60, 10)),
    (3, "+5", "LUCK", (30, 190, 230), (10, 100, 160)),
    (6, "FREE", "REBIRTH", (220, 60, 220), (120, 20, 140)),
    (7, "FREE", "FUSION", (40, 110, 245), (20, 40, 160)),
    (8, "FREE", "MUTATION", (255, 70, 110), (170, 20, 50)),
    (2, "x2", "30 MIN", (255, 210, 40), (210, 120, 10)),
]
EXTRA = ["T_Store_Rebirth", "T_Store_Fuse", "T_Store_WaveToxic"]


def icons():
    sh = Image.open(SHEET).convert("RGBA")
    w, h = sh.size
    out = []
    for k in range(6):
        cx, cy = k % 3, k // 3
        cell = sh.crop((cx * w // 3, cy * h // 2, (cx + 1) * w // 3, (cy + 1) * h // 2))
        # white background -> transparent: flood from the border so white inside the icon survives
        rgb = cell.convert("RGB")
        mask = Image.new("L", cell.size, 0)
        for seed in [(0, 0), (cell.width - 1, 0), (0, cell.height - 1), (cell.width - 1, cell.height - 1)]:
            tmp = rgb.copy()
            ImageDraw.floodfill(tmp, seed, (255, 0, 255), thresh=40)
            m = Image.eval(ImageChops.difference(tmp, Image.new("RGB", cell.size, (255, 0, 255))).convert("L"), lambda v: 255 if v < 8 else 0)
            mask = ImageChops.lighter(mask, m)
        alpha = ImageChops.invert(mask).filter(ImageFilter.GaussianBlur(1.2))
        cell.putalpha(alpha)
        out.append(cell.crop(cell.getbbox()))
    return out


import os
ICONS = icons() + [Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ui", "store_icons", n + ".png")).convert("RGBA") for n in EXTRA]
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))

# wedges: per-wedge radial gradient (bright centre-out), drawn as pieslices of shrinking radius
R_OUT = int(S * 0.47)
for k, (_, _, _, top, bot) in enumerate(WEDGES):
    a0 = -90 + k * 45 - 22.5
    for i in range(60):
        t = i / 59
        r = int(R_OUT * (1 - t * 0.85))
        col = tuple(int(bot[j] + (top[j] - bot[j]) * (1 - t) ** 0.6) for j in range(3))   # dark at the rim, bright inward
        ImageDraw.Draw(img).pieslice([C - r, C - r, C + r, C + r], a0, a0 + 45, fill=col + (255,))
# subtle gloss sweep on the upper half
gloss = Image.new("L", (S, S), 0)
ImageDraw.Draw(gloss).ellipse([C - R_OUT, C - R_OUT * 1.15, C + R_OUT, C + R_OUT * 0.25], fill=55)
gloss = gloss.filter(ImageFilter.GaussianBlur(60))
img = Image.composite(Image.new("RGBA", (S, S), (255, 255, 255, 255)), img, ImageChops.multiply(gloss, img.getchannel("A")))

d = ImageDraw.Draw(img)
# wedge dividers: gold bars with dark edge
for k in range(8):
    a = math.radians(-90 + k * 45 - 22.5)
    x1, y1 = C + math.cos(a) * R_OUT, C + math.sin(a) * R_OUT
    d.line([(C, C), (x1, y1)], fill=(60, 30, 5), width=26)
    d.line([(C, C), (x1, y1)], fill=(255, 205, 60), width=14)

# outer rim band: dark ring + gold ring + bulbs
for r, col in ((int(S * 0.5) - 2, (40, 20, 60)), (int(S * 0.495), (255, 190, 40)), (int(S * 0.48), (200, 120, 10)), (R_OUT + 4, (60, 30, 5))):
    d.ellipse([C - r, C - r, C + r, C + r], outline=col, width=max(6, int(S * 0.012)))
rr = int(S * 0.487)
for k in range(32):
    a = math.radians(k * 360 / 32)
    x, y = C + math.cos(a) * rr, C + math.sin(a) * rr
    b = 16
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d.ellipse([x - b, y - b, x + b, y + b], fill=(255, 250, 200) if k % 2 else (170, 255, 120), outline=(90, 50, 10), width=4)

# icon + two text lines per wedge, rotated so they read outward along the wedge
FONT = "C:/Windows/Fonts/impact.ttf"
f1 = ImageFont.truetype(FONT, 140)
f2 = ImageFont.truetype(FONT, 88)
for k, (ic, l1, l2, _, _) in enumerate(WEDGES):
    tile = Image.new("RGBA", (560, 900), (0, 0, 0, 0))   # local frame: wedge axis = up
    td = ImageDraw.Draw(tile)
    icon = ICONS[ic].copy()
    icon.thumbnail((280, 280), Image.LANCZOS)
    tile.alpha_composite(icon, ((560 - icon.width) // 2, 10 + (300 - icon.height) // 2))
    for txt, font, y in ((l1, f1, 330), (l2, f2, 470)):
        w = td.textlength(txt, font=font)
        td.text(((560 - w) / 2, y), txt, font=font, fill=(255, 255, 255), stroke_width=14, stroke_fill=(25, 10, 40))
    ang = k * 45                       # clockwise from top
    rot = tile.rotate(-ang, resample=Image.BICUBIC, expand=True)
    # tile centre sits at radius ~0.30*S along the wedge axis
    rc = S * 0.25
    a = math.radians(ang)
    cx, cy = C + math.sin(a) * rc, C - math.cos(a) * rc
    img.alpha_composite(rot, (int(cx - rot.width / 2), int(cy - rot.height / 2)))

# hub
for r, col in ((150, (60, 30, 5)), (138, (255, 200, 60)), (100, (120, 40, 200)), (60, (190, 255, 120))):
    d = ImageDraw.Draw(img)
    d.ellipse([C - r, C - r, C + r, C + r], fill=col)

img.save(OUT)
img.convert("RGB").resize((768, 768), Image.LANCZOS).save(OUT.replace(".png", "_preview.jpg"), quality=88)
print("FACE OK", OUT)
