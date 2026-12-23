"""One More Second emotion faces (zaiyh 2026-12-23: "the facial expressions need to match the scene").
The Eyes Down set Eli wore kept his half-shut eyes in every emotion (shocked2 = the same sleepy eyes with dots), so a
boy diving at a car looked bored. These redraw the EYES, brows and mouth on each character's own face texture
(700x700, the face accessory's layout), in the face's own colours:
  Eli: alarm (eyes wide, small irises, mouth open), strain (brows down hard, gritted teeth), worry, grin, smile, awe
  Mia: scared (small irises in wide whites, brows up, mouth open)
usage: python projects/one-more-second/studio/oms_faces.py   -> assets/roblox/talkfaces/oms/<Who>_<emo>.png + preview.jpg
Upload with the Studio MCP upload_image tool (oms_faces_upload.py), ids in assets/roblox/talkfaces/oms/ids.json."""
import os
import numpy as np
from PIL import Image, ImageDraw

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "assets", "roblox", "talkfaces", "oms")
K = 4
INK = (14, 10, 10)


def up(img): return img.resize((700 * K, 700 * K), Image.LANCZOS)
def down(img): return img.resize((700, 700), Image.LANCZOS)
def S(*v): return [int(round(x * K)) for x in v]


def line(d, pts, w, col=INK):
    if getattr(d, "dy", 0) and max(y for _, y in pts) < 300: pts = [(x, y + d.dy) for x, y in pts]   # brows follow the lowered eyes
    p = [(x * K, y * K) for x, y in pts]
    d.line(p, fill=col, width=int(w * K), joint="curve")
    for x, y in (p[0], p[-1]): d.ellipse([x - w * K / 2, y - w * K / 2, x + w * K / 2, y + w * K / 2], fill=col)


def arc(x0, y0, x1, y1, bend, n=28):   # bend > 0 bows upward
    return [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - bend * (1 - (2 * t - 1) ** 2)) for t in np.linspace(0, 1, n)]


# ---------------------------------------------------------------- Eli
def eli_eye(d, cx, cy, w, h, ir, look=(0, 0), lid=0.0, side=1, lash=11):
    """side: +1 = the eye on the picture's left (outer corner at -x). lid 0..1 cuts the top (determined / happy)."""
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    d.ellipse(S(x0 - 6, y0 - lash, x1 + 6, y1 + 5), fill=INK)                    # heavy upper lash, thin lower line
    d.ellipse(S(x0, y0, x1, y1), fill=(250, 250, 250))
    ix, iy = cx + look[0], cy + look[1]
    d.ellipse(S(ix - ir, iy - ir, ix + ir, iy + ir), fill=(62, 34, 22))
    d.ellipse(S(ix - ir + 4, iy - ir + 4, ix + ir - 4, iy + ir - 4), fill=(128, 76, 48))
    d.ellipse(S(ix - ir * 0.45, iy - ir * 0.45, ix + ir * 0.45, iy + ir * 0.45), fill=(20, 12, 10))
    d.ellipse(S(ix - ir * 0.62, iy - ir * 0.66, ix - ir * 0.12, iy - ir * 0.16), fill=(255, 255, 255))
    ox = x0 - 6 if side > 0 else x1 + 6                                           # lash flick at the outer corner
    d.polygon(S(ox, cy - h * 0.2, ox - side * 26, cy - h * 0.42, ox + side * 22, cy - h * 0.45), fill=INK)
    if lid > 0:                                                                   # a skin lid under a hard lash line, slanting to the nose
        yo, yi = y0 - lash - 4 + h * lid * 0.55, y0 - lash - 4 + h * lid * 1.15   # outer, inner
        xo, xi = (x0 - 34, x1 + 12) if side > 0 else (x1 + 34, x0 - 12)
        d.polygon(S(xo, yo, xi, yi, xi, y0 - 60, xo, y0 - 60), fill=d.skin)
        line(d, [(xo, yo), (xi, yi)], 12)


def eli(emo):
    src = Image.open(os.path.join(D, "..", "eyesdown", "Eli.png")).convert("RGB")   # his recoloured (brown-eyed) neutral face
    skin = src.getpixel((20, 20))
    big = up(src); d = ImageDraw.Draw(big); d.skin = skin
    keep_eyes = emo in ("grin", "smile")
    if not keep_eyes:
        d.rectangle(S(50, 215, 650, 400), fill=skin)                              # brows + eyes out
        d.dy = 22
    else:
        d.rectangle(S(50, 215, 650, 275), fill=skin)                              # brows only
    d.rectangle(S(280, 470, 420, 560), fill=skin)                                 # mouth out
    L, R, Y = 196, 504, 372   # low on the face: at 348 his fringe cut the top of the eyes in the s2 close-up
    if emo == "alarm":
        for cx, sd in ((L, 1), (R, -1)): eli_eye(d, cx, Y, 176, 140, 31, side=sd)
        line(d, arc(96, 236, 280, 214, 26), 15); line(d, arc(420, 214, 604, 236, 26), 15)          # brows shot up
        d.ellipse(S(300, 476, 400, 580), fill=INK); d.ellipse(S(309, 485, 391, 571), fill=(96, 30, 34))
        d.pieslice(S(318, 530, 382, 590), 180, 360, fill=(214, 110, 110))
        d.rectangle(S(320, 486, 380, 500), fill=(250, 250, 250))
    elif emo == "awe":
        for cx, sd in ((L, 1), (R, -1)): eli_eye(d, cx, Y, 168, 122, 36, look=(0, 2), side=sd)
        line(d, arc(100, 250, 282, 236, 18), 14); line(d, arc(418, 236, 600, 250, 18), 14)
        d.ellipse(S(333, 498, 367, 540), fill=INK); d.ellipse(S(339, 504, 361, 534), fill=(96, 30, 34))
    elif emo == "strain":
        for cx, sd in ((L, 1), (R, -1)): eli_eye(d, cx, Y + 4, 172, 124, 32, look=(sd * 6, 0), lid=0.3, side=sd)
        line(d, [(92, 244), (200, 250), (296, 290)], 17); line(d, [(404, 290), (500, 250), (608, 244)], 17)   # brows driven down to the nose
        d.rounded_rectangle(S(296, 494, 404, 548), radius=12 * K, fill=INK)
        d.rounded_rectangle(S(303, 501, 397, 541), radius=8 * K, fill=(250, 250, 250))
        line(d, [(303, 521), (397, 521)], 4)
        for x in (327, 350, 373): line(d, [(x, 502), (x, 540)], 4)
        d.ellipse(S(604, 300, 626, 334), fill=(150, 205, 240)); d.polygon(S(604, 312, 615, 284, 626, 312), fill=(150, 205, 240))   # sweat
    elif emo == "worry_talk":   # worry with the mouth open on a syllable (s18 "Did they paint these?")
        for cx, sd in ((L, 1), (R, -1)): eli_eye(d, cx, Y, 166, 112, 36, look=(0, 4), side=sd)
        line(d, [(98, 262), (190, 244), (288, 216)], 15); line(d, [(412, 216), (510, 244), (602, 262)], 15)
        d.ellipse(S(318, 500, 382, 556), fill=INK); d.ellipse(S(325, 507, 375, 549), fill=(96, 30, 34)); d.pieslice(S(332, 528, 368, 566), 180, 360, fill=(214, 110, 110))
        d.ellipse(S(604, 300, 626, 334), fill=(150, 205, 240)); d.polygon(S(604, 312, 615, 284, 626, 312), fill=(150, 205, 240))
    elif emo == "worry":
        for cx, sd in ((L, 1), (R, -1)): eli_eye(d, cx, Y, 166, 112, 36, look=(0, 4), side=sd)
        line(d, [(98, 262), (190, 244), (288, 216)], 15); line(d, [(412, 216), (510, 244), (602, 262)], 15)   # inner ends up
        line(d, arc(320, 530, 380, 530, 11), 8)   # a frown (bend > 0 bows upward); the first one bowed down and read as a smile
        d.ellipse(S(604, 300, 626, 334), fill=(150, 205, 240)); d.polygon(S(604, 312, 615, 284, 626, 312), fill=(150, 205, 240))
    elif emo == "grin":
        line(d, arc(84, 252, 286, 240, 22), 15); line(d, arc(414, 240, 616, 252, 22), 15)
        d.pieslice(S(286, 448, 414, 562), 0, 180, fill=INK); d.pieslice(S(294, 456, 406, 552), 0, 180, fill=(250, 250, 250))
        d.rectangle(S(286, 499, 414, 507), fill=INK)
        line(d, [(280, 503), (420, 503)], 9)
    elif emo == "smile":
        line(d, arc(84, 256, 286, 246, 16), 15); line(d, arc(414, 246, 616, 256, 16), 15)
        line(d, arc(308, 510, 392, 510, -16), 8)
    # ---- the house (s34-s52): he comes home glad, is not known, and goes numb
    elif emo == "glad":         # open, awake eyes and a real smile (s37 "I'm okay, Mom": he expects the hug)
        for cx, sd in ((L, 1), (R, -1)): eli_eye(d, cx, Y, 164, 112, 36, side=sd)
        line(d, arc(100, 252, 284, 240, 18), 14); line(d, arc(416, 240, 600, 252, 18), 14)
        line(d, arc(300, 508, 400, 508, -20), 9)
    elif emo == "glad_talk":
        for cx, sd in ((L, 1), (R, -1)): eli_eye(d, cx, Y, 164, 112, 36, side=sd)
        line(d, arc(100, 252, 284, 240, 18), 14); line(d, arc(416, 240, 600, 252, 18), 14)
        d.pieslice(S(300, 462, 400, 566), 0, 180, fill=INK); d.pieslice(S(308, 470, 392, 556), 0, 180, fill=(96, 30, 34))
        d.pieslice(S(326, 524, 374, 572), 180, 360, fill=(214, 110, 110)); d.rectangle(S(312, 514, 388, 524), fill=(250, 250, 250))
    elif emo == "flat":         # the smile is gone, nothing has replaced it yet (s38 edge, s39 start)
        for cx, sd in ((L, 1), (R, -1)): eli_eye(d, cx, Y, 164, 110, 36, side=sd)
        line(d, [(100, 250), (284, 246)], 14); line(d, [(416, 246), (600, 250)], 14)
        line(d, [(318, 520), (382, 520)], 8)
    elif emo in ("hurt", "tear"):   # brows up in the middle, mouth pulled down, lower lids wet; "tear" = one on the lid (s44)
        for cx, sd in ((L, 1), (R, -1)):
            eli_eye(d, cx, Y, 166, 112, 37, look=(0, 6), side=sd)
            line(d, arc(cx - 60, Y + 56, cx + 60, Y + 56, -14), 7, (150, 205, 240))      # wet lower lid
        line(d, [(100, 268), (192, 246), (290, 212)], 15); line(d, [(410, 212), (508, 246), (600, 268)], 15)
        line(d, arc(322, 534, 378, 534, 13), 8)
        if emo == "tear":
            d.ellipse(S(250, 430, 274, 468), fill=(150, 205, 240)); d.polygon(S(250, 444, 262, 410, 274, 444), fill=(150, 205, 240))
    elif emo == "numb":         # eyes open but heavy, level brows, a small straight mouth (s45-s47)
        for cx, sd in ((L, 1), (R, -1)): eli_eye(d, cx, Y + 2, 164, 108, 35, look=(0, 8), lid=0.22, side=sd)
        line(d, [(102, 262), (284, 250)], 14); line(d, [(416, 250), (598, 262)], 14)
        line(d, [(324, 526), (376, 526)], 7)
    elif emo == "dread":        # eyes wide with white all round, small pupils, mouth just open (s47-s51)
        for cx, sd in ((L, 1), (R, -1)): eli_eye(d, cx, Y, 176, 138, 27, look=(0, 4), side=sd)
        line(d, [(98, 250), (190, 226), (288, 204)], 15); line(d, [(412, 204), (510, 226), (602, 250)], 15)
        d.ellipse(S(326, 506, 374, 548), fill=INK); d.ellipse(S(332, 512, 368, 542), fill=(96, 30, 34))
    return down(big)


# ---------------------------------------------------------------- Mia
def mia(emo):
    src = Image.open(os.path.join(D, "Mia_src.png")).convert("RGB")
    a = np.array(src).astype(int); skin = tuple(int(v) for v in a[20, 20])
    out = src.copy()
    if emo == "scared":
        dr = ImageDraw.Draw(out)
        for cx in (225, 478):                                                     # whites over the big iris (the lash above y 288 and the lower line stay)
            m = Image.new("L", (700, 700), 0); md = ImageDraw.Draw(m); md.ellipse((cx - 54, 325 - 54, cx + 54, 325 + 54), fill=255)
            md.rectangle((0, 0, 700, 289), fill=0); md.rectangle((0, 359, 700, 700), fill=0)
            out.paste((247, 247, 251), (0, 0), m)
            r = 46; crop = src.crop((cx - r, 325 - r, cx + r, 325 + r)).resize((58, 58), Image.LANCZOS)   # her own iris, shrunk: white all round it
            mask = Image.new("L", (58, 58), 0); ImageDraw.Draw(mask).ellipse((2, 2, 55, 55), fill=255)
            out.paste(crop, (cx - 29, 326 - 29), mask)
    big = up(out); d = ImageDraw.Draw(big)
    if emo == "scared":
        d.rectangle(S(92, 205, 302, 247), fill=skin); d.rectangle(S(428, 172, 572, 250), fill=skin)
        line(d, [(104, 236), (200, 218), (292, 186)], 14); line(d, [(408, 186), (500, 218), (596, 236)], 14)   # inner ends up
        d.rectangle(S(286, 462, 414, 524), fill=skin)
        d.ellipse(S(312, 462, 388, 548), fill=(92, 22, 30)); d.ellipse(S(319, 469, 381, 541), fill=(150, 44, 56))
        d.pieslice(S(326, 506, 374, 556), 180, 360, fill=(240, 138, 140))
        d.rectangle(S(328, 470, 372, 481), fill=(250, 250, 250))
        d.ellipse(S(96, 300, 116, 332), fill=(150, 205, 240)); d.polygon(S(96, 312, 106, 286, 116, 312), fill=(150, 205, 240))
    if emo == "talk":   # her own eyes, the mouth open on a syllable (s31 "You can let go now", s36 "That boy saved me")
        d.rectangle(S(286, 462, 414, 524), fill=skin)
        d.ellipse(S(316, 468, 384, 522), fill=(92, 22, 30)); d.ellipse(S(322, 474, 378, 516), fill=(150, 44, 56))
        d.pieslice(S(330, 494, 370, 530), 180, 360, fill=(240, 138, 140))
        d.rectangle(S(330, 474, 370, 483), fill=(250, 250, 250))
    return down(big)


if __name__ == "__main__":
    made = []
    for e in ("alarm", "awe", "strain", "worry", "grin", "smile", "worry_talk", "glad", "glad_talk", "flat", "hurt", "tear", "numb", "dread"):
        im = eli(e); im.save(os.path.join(D, f"Eli_{e}.png")); made.append(im)
    for e in ("scared", "talk"):
        im = mia(e); im.save(os.path.join(D, f"Mia_{e}.png")); made.append(im)
    made.append(Image.open(os.path.join(D, "Eli_src.png")).convert("RGB")); made.append(Image.open(os.path.join(D, "Mia_src.png")).convert("RGB"))
    T = 300; sh = Image.new("RGB", (T * 5, T * ((len(made) + 4) // 5)))
    for i, im in enumerate(made): sh.paste(im.resize((T, T), Image.LANCZOS), ((i % 5) * T, (i // 5) * T))
    sh.save(os.path.join(D, "preview.jpg"), quality=85); print(len(made), "faces")
