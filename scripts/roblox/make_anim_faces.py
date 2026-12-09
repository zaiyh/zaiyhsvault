"""Talking and blinking versions of every face, for the Blender video renderer (scripts/blender/render_video.py).
  <face>__open.png : the same eyes with the mouth open (or, for a face whose mouth is already open, closed): a talk frame
  <face>__blink.png: the same mouth with the eyes shut
Face Kit 2 faces (assets/roblox/faces/kit2) are rebuilt from their parts; the comic decals (faces/map.json, the mayor's)
are whole pictures, so their mouth region is stretched open and their eye region squashed shut.
  python scripts/roblox/make_anim_faces.py"""
import os, json, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from make_kit_faces import FACES, OUT as KIT, PARTS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
COMIC = os.path.join(ROOT, "assets", "roblox", "faces")
OPEN = {"Happy32": "D22", "Happy42": "D22", "Happy52": "D22", "Teeth2": "D22", "Mean2": "Chub2",
        "Neutral2": "Ohmygod2", "Neutral22": "Ohmygod2", "Neutral32": "Ohmygod2", "Shrug2": "Ohmygod2", "Wiggly2": "Ohmygod2",
        "Sad2": "Chub2", "Sad22": "Chub2", "Gruuuu2": "Chub2",
        # already open: the talk frame closes it
        "D2": "Happy32", "D22": "Happy32", "D4": "Neutral2", "Ohmygod2": "D4", "Aaaaa2": "Gruuuu2", "Chub2": "Neutral22"}

def part(p): return Image.open(os.path.join(PARTS, p + ".png")).convert("RGBA").resize((256, 256), Image.LANCZOS)
def stack(eyes, mouth):   # as make_kit_faces: eyes 14 px lower
    return Image.alpha_composite(part(mouth), part(eyes).transform((256, 256), Image.AFFINE, (1, 0, 0, 0, 1, -14)))

def bands(a):
    """(eye rows, mouth rows) of a whole decal: the inked rows split at the widest empty gap"""
    rows = np.where((a > 60).sum(1) > 0)[0]
    gaps = [(rows[i + 1] - rows[i], i) for i in range(len(rows) - 1)]
    g, i = max(gaps)
    return (rows[0], rows[i] + 1), (rows[i + 1], rows[-1] + 1)

def comic_open(im):
    a = np.array(im); (_e0, _e1), (m0, m1) = bands(a[..., 3]); h = m1 - m0; W = a.shape[1]
    top = Image.fromarray(a[:m0]); mouth = Image.fromarray(a[m0:m1])
    if h < a.shape[0] * 0.06:   # a line mouth: an open dark oval in its place
        out = Image.fromarray(a.copy()); arr = np.array(out); arr[m0:m1] = 0; out = Image.fromarray(arr)
        cols = np.where(a[m0:m1, :, 3].max(0) > 60)[0]; cx, cy = (cols[0] + cols[-1]) / 2, (m0 + m1) / 2; rx = max(6, (cols[-1] - cols[0]) * 0.22); ry = rx * 1.2
        yy, xx = np.mgrid[0:a.shape[0], 0:W]; m = ((xx - cx) / rx) ** 2 + ((yy - cy - ry * 0.4) / ry) ** 2 < 1
        arr = np.array(out); arr[m] = (15, 10, 10, 255); return Image.fromarray(arr)
    tall = mouth.resize((W, int(h * 1.55)), Image.LANCZOS)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.paste(top, (0, 0)); out.alpha_composite(tall, (0, m0)); return out

def comic_blink(im):
    a = np.array(im); (e0, e1), _ = bands(a[..., 3]); h = e1 - e0
    arr = a.copy(); arr[e0:e1] = 0; out = Image.fromarray(arr)
    eyes = Image.fromarray(a[e0:e1]).resize((a.shape[1], max(3, int(h * 0.14))), Image.LANCZOS)
    out.alpha_composite(eyes, (0, e0 + int(h * 0.55))); return out

def main():
    n = 0
    for name, (eyes, mouth) in FACES.items():
        stack(eyes, OPEN.get(mouth, "Ohmygod2")).save(os.path.join(KIT, name + "__open.png"))
        stack("Closed2", mouth).save(os.path.join(KIT, name + "__blink.png")); n += 1
    fm = {k: v for k, v in json.load(open(os.path.join(COMIC, "map.json"))).items() if not k.startswith("_")}
    for p in sorted(set(fm.values())):
        src = os.path.join(COMIC, p + ".png")
        if not os.path.exists(src): continue
        im = Image.open(src).convert("RGBA")
        comic_open(im).save(os.path.join(COMIC, p + "__open.png")); comic_blink(im).save(os.path.join(COMIC, p + "__blink.png")); n += 1
    print(n, "faces given talk and blink frames")

if __name__ == "__main__":
    main()
