"""Calm faces from Roblox Face Kit 2 (zaiyh, liars-blue: the old decals read "too goofy for the story").
Face Kit 2's textures are single parts on the standard Roblox face layout: a pair of eyes OR a mouth (<Name>2_diff.png).
Each story face = one eyes part over one mouth part, written as assets/roblox/faces/kit2/<story face>.png; r6.face_decal
uses these for everyone except the mayor, who keeps the comic decals (zaiyh: "those are awesome").
  python scripts/roblox/make_kit_faces.py [<Face Kit 2 folder, to refresh assets/roblox/faces/kit2/parts>]"""
import os, shutil, sys
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "assets", "roblox", "faces", "kit2"); PARTS = os.path.join(OUT, "parts")

FACES = {   # story face name: (eyes, mouth), Face Kit 2 part names without "_diff.png"
    "neutralTalk": ("Dot4", "Neutral2"), "smug": ("Gru2", "Mean2"), "eyesClosedTalk": ("Closed2", "Happy52"),
    "proud": ("Ohwow2", "Happy52"), "grin": ("Dot4", "Happy32"), "embarrassed": ("Woah2", "Wiggly2"),
    "laugh": ("Hehe2", "D2"), "mischief": ("Wink2", "Mean2"), "happyArcs": ("Ohwow2", "Happy32"),
    "starstruck": ("Heart2", "Happy32"), "deadpan": ("Gru2", "Neutral32"), "determined": ("Angry2", "Neutral22"),
    "surprised": ("Normal2", "Ohmygod2"), "confused": ("Geo2", "Shrug2"), "heartbroken": ("Sorry2", "Sad22"),
    "cheeky": ("Wink2", "Happy52"), "bigHappy": ("Hehe2", "Happy32"), "awkward": ("Small2", "Wiggly2"),
    "blank": ("Small2", "Neutral2"), "dotSmile": ("Small2", "Happy52"), "sweatSmile": ("Sorry2", "Happy42"),
    "worried": ("Sorry2", "Sad2"), "hopeful": ("Normal2", "Happy52"), "excited": ("Normal2", "D22"),
    "squeeze": ("Regret2", "Neutral22"), "panicked": ("Dilated2", "Aaaaa2"), "terrified": ("Woah2", "Chub2"),
    "shocked": ("Small2", "Ohmygod2"), "mouthSmall": ("Dot4", "D4"), "gloomy": ("Tired2", "Sad22"),
    "angryFrown": ("Angry2", "Sad22"), "suspicious": ("Gru2", "Shrug2"), "thinking": ("Woop2", "Neutral2"),
    "triumphant": ("Ohwow2", "Teeth2"), "nervous": ("Sorry2", "Wiggly2"), "hollowShock": ("Small2", "D4"),
    "inLove": ("Heart2", "Happy52"), "sternTalk": ("Angry2", "Neutral22"), "stern": ("Angry2", "Neutral2"),
    "wink": ("Wink2", "Happy32"), "pout": ("Dot4", "Sad2"), "touched": ("Sorry2", "Happy52"),
    "holdingTears": ("Woah2", "Sad22"), "angryTalk": ("Bocchi2", "Chub2"), "fuming": ("Bocchi2", "Gruuuu2"),
    "relieved": ("Yup2", "Happy52"), "sleep": ("Closed2", "Neutral2"),
    "crying": ("Woah2", "Sad22"), "sick": ("Tired2", "Sad22"),
}
MOUTH_SCALE = {"sick": (0.55, 18)}
PAINT = {   # painted on top of the kit parts (royals, zaiyh: "see him crying a little"; "Mom visibly sick, see her eyes")
    "crying": ("tears", "blush"), "sick": ("bags", "pale", "sweat"),
}

def eye_centres(eyes_img):
    """x centre and bottom of each eye of an eyes part (after the 14 px drop)"""
    A = eyes_img.getchannel("A"); out = []
    for x0, x1 in ((0, 128), (128, 256)):
        bb = A.crop((x0, 0, x1, 256)).getbbox()
        if bb: out.append(((bb[0] + bb[2]) / 2 + x0, bb[3] + 14))
    return out

def paint(im, eyes_img, marks):
    import math
    from PIL import ImageDraw
    d = ImageDraw.Draw(im, "RGBA"); ec = eye_centres(eyes_img)
    for (cx, by) in ec:
        if "tears" in marks:   # wet lower lids, a stream down each cheek that wobbles, a drop at the end with a glint
            d.arc((cx - 20, by - 26, cx + 20, by + 6), 20, 160, fill=(120, 196, 236, 245), width=4)
            o = -14 if cx < 128 else 14                                                     # down the outer cheek, clear of the mouth
            for k in range(19):
                y = by + 2 + k * 3; x = cx + o + 2.2 * math.sin(k * 0.7)
                d.ellipse((x - 4.5, y - 3, x + 4.5, y + 3), fill=(140, 206, 242, 235))
            yd = by + 64; d.ellipse((cx + o - 7, yd - 8, cx + o + 7, yd + 10), fill=(140, 206, 242, 245)); d.ellipse((cx + o - 3, yd - 4, cx + o, yd), fill=(255, 255, 255, 255))
        if "bags" in marks:
            d.arc((cx - 22, by - 18, cx + 22, by + 10), 25, 155, fill=(96, 66, 86, 200), width=4)
            d.arc((cx - 20, by - 12, cx + 20, by + 16), 30, 150, fill=(128, 98, 118, 130), width=3)
    if "blush" in marks:
        for (cx, by) in ec: d.ellipse((cx - 22, by + 14, cx + 4, by + 26), fill=(232, 120, 140, 150))
    if "pale" in marks:
        for (cx, by) in ec: d.ellipse((cx - 24, by + 16, cx + 6, by + 32), fill=(168, 178, 152, 110))
    if "sweat" in marks: d.ellipse((186, 70, 196, 88), fill=(150, 214, 240, 235)); d.polygon(((186, 76), (196, 76), (191, 62)), fill=(150, 214, 240, 235))
    return im

FIXED = {   # a cast member's own fixed face (cast "faceImage") -> expression variants <image>_<face>.png, which r6.head
    # uses when that face is asked for. Measured on the 448 px image: eye dots, brow boxes, mouth box.
    "Part131": {"eyes": ((150, 168), (310, 156)), "brows": ((95, 116, 214, 156), (250, 103, 365, 144), (250, 134, 294, 152)), "mouth": (160, 320, 300, 356),
                "blink_r": 18, "blink_box": {"rage": (32, 19, 0), "grin": (27, 13, 2)}, "open": (30, 10, 16),
                "variants": {"crying": ("tears", "blush", "sadbrows", "frown"), "rage": ("tears", "angrybrows", "shout", "whiteeyes"), "grin": ("surebrows", "sharplids", "smirk")}},   # Ren (royals)
    "lina_neko": {"eyes": ((325, 557), (700, 557)), "eyebox": ((88, 492, 447, 612), (583, 492, 937, 612)), "mouth": (478, 800, 548, 842),
                  "open": (22, 14, 18), "lw": 12, "variants": {}},   # Lina (royals): talking and blinking only
}

def fixed_variants():
    import math
    from PIL import ImageDraw
    for name, f in FIXED.items():
        src = Image.open(os.path.join(ROOT, "assets", "roblox", "faces", name + ".png")).convert("RGBA")
        for face, marks in f["variants"].items():
            im = src.copy(); px = im.load(); d = ImageDraw.Draw(im, "RGBA"); K = (20, 20, 20, 255)
            def wipe(b):
                for x in range(b[0], b[2]):
                    for y in range(b[1], b[3]): px[x, y] = (0, 0, 0, 0)
            if "sadbrows" in marks:   # inner ends up: grief
                for b in f["brows"]: wipe(b)
                (lx, ly), (rx, ry) = f["eyes"]
                d.line(((lx - 42, ly - 22), (lx + 34, ly - 44)), fill=K, width=8); d.line(((rx + 42, ry - 22), (rx - 34, ry - 44)), fill=K, width=8)
            if "whiteeyes" in marks:   # the rage reference: the eye goes white, a tiny red pupil
                for (cx, cy) in f["eyes"]:
                    wipe((int(cx - 24), int(cy - 20), int(cx + 24), int(cy + 20)))
                    d.ellipse((cx - 30, cy - 17, cx + 30, cy + 17), fill=(255, 255, 255, 255), outline=K, width=6)
                    d.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=(120, 0, 0, 255)); d.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=(255, 30, 30, 255))
            if "angrybrows" in marks:   # inner ends driven down: fury
                for b in f["brows"]: wipe(b)
                (lx, ly), (rx, ry) = f["eyes"]
                d.line(((lx - 44, ly - 48), (lx + 38, ly - 18)), fill=K, width=11); d.line(((rx + 44, ry - 48), (rx - 38, ry - 18)), fill=K, width=11)
            if "shout" in marks:      # mouth wide open: a dark shout with a row of top teeth
                wipe(f["mouth"]); x0, y0, x1, y1 = f["mouth"]; cx = (x0 + x1) / 2
                d.ellipse((cx - 52, y0 - 22, cx + 52, y1 + 40), fill=(60, 18, 22, 255), outline=K, width=7)
                d.chord((cx - 44, y0 - 16, cx + 44, y0 + 30), 180, 360, fill=(250, 248, 240, 255))
            if "grin" in marks:       # a cocky grin: lopsided, his right corner hiked up, teeth on that side, a crease (zaiyh 2026-12-10, shot 40)
                wipe(f["mouth"]); x0, y0, x1, y1 = f["mouth"]; cx = (x0 + x1) / 2; L, R = (cx - 52, y0 + 22), (cx + 62, y0 - 8)
                top = [(L[0] + (R[0] - L[0]) * t, L[1] + (R[1] - L[1]) * t ** 1.6) for t in [k / 20 for k in range(21)]]   # flat on the left, sweeping up on the right
                bot = [(R[0] + (L[0] - R[0]) * t, R[1] + (L[1] - R[1]) * t + 52 * math.sin(math.pi * t ** 0.8) * (1 - 0.55 * t)) for t in [k / 20 for k in range(1, 20)]]
                d.polygon(top + bot, fill=(250, 248, 240, 255)); d.line(top + bot + [top[0]], fill=K, width=8, joint="curve")
                d.line([(R[0] + 3, R[1] + 4), (R[0] + 10, R[1] - 4), (R[0] + 13, R[1] - 14)], fill=K, width=6, joint="curve")   # the smirk crease
            if "cockybrows" in marks:   # one brow low and flat over a squint, the other hiked up in an arch
                for b in f["brows"]: wipe(b)
                (lx, ly), (rx, ry) = f["eyes"]
                d.line(((lx - 46, ly - 30), (lx + 40, ly - 24)), fill=K, width=11)
                d.arc((rx - 48, ry - 84, rx + 48, ry - 20), 200, 340, fill=K, width=11)
            if "surebrows" in marks:   # the confident look zaiyh sent (2026-12-10): both brows driven in and down, calmer than rage
                for b in f["brows"]: wipe(b)
                (lx, ly), (rx, ry) = f["eyes"]
                for (a0, a1) in (((lx - 48, ly - 48), (lx + 36, ly - 18)), ((rx + 48, ry - 48), (rx - 36, ry - 18))):
                    d.line((a0, a1), fill=K, width=12)
                    for (px_, py_), r in ((a0, 4), (a1, 6)): d.ellipse((px_ - r, py_ - r, px_ + r, py_ + r), fill=K)   # rounded, thicker at the inner end
            if "sharplids" in marks:   # narrowed eyes: the dot cut by a lid that slants down to the nose
                for (ex, ey) in f["eyes"]:
                    s = 1 if ex < 224 else -1; ya, yb = ey - 9, ey - 2          # lid height at the outer and inner end
                    for x in range(int(ex - 22), int(ex + 22)):
                        t = (x - (ex - 22 * s)) / (44 * s); yl = ya + (yb - ya) * t
                        for y in range(int(ey - 24), int(yl)):
                            if (x - ex) ** 2 + (y - ey) ** 2 < 18 ** 2: px[x, y] = (0, 0, 0, 0)   # only the dot, never the brow above it
                    d.line(((ex - 24 * s, ya - 1), (ex + 24 * s, yb - 1)), fill=K, width=7)
            if "smirk" in marks:       # a small closed mouth, one corner turned up
                wipe(f["mouth"]); x0, y0, x1, y1 = f["mouth"]; cx = (x0 + x1) / 2
                d.line([(cx - 34, y0 + 18), (cx + 24, y0 + 16), (cx + 38, y0 + 8), (cx + 44, y0 + 2)], fill=K, width=9, joint="curve")
            if "smuglids" in marks:   # heavy lids: the top of each eye dot shaved off flat
                for (ex, ey) in f["eyes"]:
                    for x in range(int(ex - 20), int(ex + 20)):
                        for y in range(int(ey - 22), int(ey - 6)): px[x, y] = (0, 0, 0, 0)
                    d.line(((ex - 17, ey - 5), (ex + 17, ey - 7)), fill=K, width=6)
            if "frown" in marks:      # a trembling frown
                wipe(f["mouth"]); x0, y0, x1, y1 = f["mouth"]; cx = (x0 + x1) / 2; pts = []
                for k in range(41):
                    t = k / 40 * 2 - 1; pts.append((cx + t * 62, y0 + 30 - 22 * (1 - t * t) + 3.0 * math.sin(k * 0.45)))
                d.line(pts, fill=K, width=8, joint="curve")
            for (cx, cy) in f["eyes"]:
                o = -20 if cx < 224 else 20
                if "tears" in marks:
                    d.arc((cx - 30, cy - 28, cx + 30, cy + 22), 20, 160, fill=(120, 196, 236, 245), width=6)
                    for k in range(30):
                        y = cy + 18 + k * 4.5; x = cx + o + 3.5 * math.sin(k * 0.6)
                        d.ellipse((x - 7, y - 5, x + 7, y + 5), fill=(140, 206, 242, 235))
                    yd = cy + 160; d.ellipse((cx + o - 11, yd - 12, cx + o + 11, yd + 15), fill=(140, 206, 242, 245)); d.ellipse((cx + o - 5, yd - 6, cx + o, yd), fill=(255, 255, 255, 255))
                if "blush" in marks: d.ellipse((cx - 40, cy + 34, cx + 4, cy + 54), fill=(232, 120, 140, 140))
            im.save(os.path.join(ROOT, "assets", "roblox", "faces", f"{name}_{face}.png"))
        talk_blink(name, f)

def talk_blink(name, f):
    """<face>__blink.png (eyes shut) and <face>__open.png (mouth open) for a fixed face and each of its variants: the
    renderer swaps them in for blinks and for the spoken words (zaiyh 2026-12-11: faces must talk)"""
    from PIL import ImageDraw
    K = (20, 20, 20, 255); lw = f.get("lw", 7); D = os.path.join(ROOT, "assets", "roblox", "faces")
    for face in [""] + list(f["variants"]):
        stem = name + ("_" + face if face else ""); src = Image.open(os.path.join(D, stem + ".png")).convert("RGBA")
        im = src.copy(); px = im.load(); d = ImageDraw.Draw(im, "RGBA")
        for i, (cx, cy) in enumerate(f["eyes"]):
            if "eyebox" in f: box, r2 = f["eyebox"][i], None
            else:
                rx, ry, dy = f.get("blink_box", {}).get(face, (f["blink_r"], f["blink_r"], 0))   # rage's white eye, grin's lid lines are wider
                cy0 = cy; cy = cy + dy; box = (int(cx - rx), int(cy - ry), int(cx + rx) + 1, int(cy + ry) + 1)
            for x in range(box[0], box[2]):
                for y in range(box[1], box[3]):
                    if "eyebox" in f or ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 < 1: px[x, y] = (0, 0, 0, 0)
            w = (box[2] - box[0]) / 2 * 0.82; o = cx - (box[0] + box[2]) / 2
            d.arc((cx - w - o, cy - w * 0.45, cx + w - o, cy + w * 0.3), 20, 160, fill=K, width=lw)   # a shut lid, curving down
        im.save(os.path.join(D, stem + "__blink.png"))
        if face == "rage": shutil.copyfile(os.path.join(D, stem + ".png"), os.path.join(D, stem + "__open.png")); continue   # already shouting
        im = src.copy(); px = im.load(); d = ImageDraw.Draw(im, "RGBA"); x0, y0, x1, y1 = f["mouth"]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        for x in range(x0, x1):
            for y in range(y0, y1): px[x, y] = (0, 0, 0, 0)
        hw, up, dn = f["open"]
        if face == "grin":   # still the smirk: a small lopsided opening, the corner curled up
            d.chord((cx - 30, y0 + 2, cx + 30, y0 + 30), 0, 180, fill=(70, 22, 28, 255), outline=K, width=7)
            d.line([(cx + 24, y0 + 12), (cx + 38, y0 + 8), (cx + 44, y0 + 2)], fill=K, width=8, joint="curve")
        else: d.ellipse((cx - hw, cy - up, cx + hw, cy + dn), fill=(70, 22, 28, 255), outline=K, width=max(4, lw - 2))
        im.save(os.path.join(D, stem + "__open.png"))

def main(kit=None):
    os.makedirs(PARTS, exist_ok=True)
    used = sorted({p for pair in FACES.values() for p in pair})
    if kit:   # copy only the parts the faces use into the vault (small PNGs), so the build does not depend on Documents
        for p in used: shutil.copyfile(os.path.join(kit, p + "_diff.png"), os.path.join(PARTS, p + ".png"))
    for name, (eyes, mouth) in FACES.items():
        # parts share one face layout at different resolutions (128/224/256): scale to 256 and stack without moving
        a, b = (Image.open(os.path.join(PARTS, p + ".png")).convert("RGBA").resize((256, 256), Image.LANCZOS) for p in (eyes, mouth))
        # eyes 14 px lower: this cast's fringes (the narrator's, Grandma's) hid the kit's eye line
        if name in MOUTH_SCALE:   # a smaller mouth, set lower (a wide frown under long hair read as a mustache)
            k, dy = MOUTH_SCALE[name]; bb = b.getchannel("A").getbbox(); cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
            b = b.transform(b.size, Image.AFFINE, (1 / k, 0, cx - cx / k, 0, 1 / k, cy - (cy + dy) / k), Image.BICUBIC)
        im = Image.alpha_composite(b, a.transform(a.size, Image.AFFINE, (1, 0, 0, 0, 1, -14)))
        if name in PAINT: im = paint(im, a, PAINT[name])
        im.save(os.path.join(OUT, name + ".png"))
    fixed_variants()
    print(len(FACES), "faces from", len(used), "parts ->", OUT)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
