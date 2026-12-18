"""Recolour the CC0 furniture textures (furniture_src -> furniture_tex): Blender tints don't survive the FBX import, so the colour
lives in the image. name: (source, low colour, high colour) gradient-mapped from the source's grain; None = keep the photo's colour."""
import os, sys
from PIL import Image, ImageOps, ImageEnhance
H = os.path.dirname(os.path.abspath(__file__)); SRC, OUT = os.path.join(H, "furniture_src"), os.path.join(H, "furniture_tex"); os.makedirs(OUT, exist_ok=True)
T = {"oldwood": ("wood_cabinet_worn_long", None, .7), "walnut": ("black_walnut_veneer_01", ((28, 14, 7), (105, 60, 30)), 1),
     "velvet": ("velour_velvet", ((40, 4, 8), (120, 20, 28)), 1), "leather": ("brown_leather", None, .85), "linen": ("rough_linen", ((150, 140, 120), (215, 205, 185)), 1),
     "stone": ("leather_white", ((105, 100, 92), (178, 172, 160)), 1), "rust": ("rusty_metal_02", None, .9), "enamel": ("leather_white", ((170, 175, 172), (225, 228, 222)), 1),
     "vinyl": ("leather_white", ((60, 105, 110), (120, 170, 172)), 1), "steel": ("american_walnut_veneer", ((70, 72, 74), (140, 142, 145)), 1)}
for n, (src, grad, k) in T.items():
    im = Image.open(os.path.join(SRC, f"{src}_diff.jpg")).convert("RGB").resize((1024, 1024))   # UEFN validation: power-of-2 sizes only (linen is 1024x1026)
    if grad: g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1); im = ImageOps.colorize(g, grad[0], grad[1])
    if k != 1: im = ImageEnhance.Brightness(im).enhance(k)
    im.save(os.path.join(OUT, f"{n}_diff.jpg"), quality=92)
    for m in ("nor", "rough"): Image.open(os.path.join(SRC, f"{src}_{m}.jpg")).resize((1024, 1024)).save(os.path.join(OUT, f"{n}_{m}.jpg"), quality=92)
    print(n, flush=True)
# stained ticking for the asylum mattresses: linen with the rust map's blotches multiplied in
lin = Image.open(os.path.join(OUT, "linen_diff.jpg")).convert("RGB"); ru = ImageOps.grayscale(Image.open(os.path.join(SRC, "rusty_metal_02_diff.jpg")))
st = ImageOps.colorize(ImageOps.autocontrast(ru), (110, 85, 50), (255, 255, 255))
from PIL import ImageChops
ImageChops.multiply(lin, st).save(os.path.join(OUT, "stained_diff.jpg"), quality=92)
for m in ("nor", "rough"): Image.open(os.path.join(OUT, f"linen_{m}.jpg")).save(os.path.join(OUT, f"stained_{m}.jpg"), quality=92)
print("stained")
# junkyard (zaiyh 2026-12-18: "the junkyard map is terrible"): car paint flaking to rust, galvanized tin with rust runs, tyre rubber
import numpy as np
rs = np.asarray(Image.open(os.path.join(SRC, "rusty_metal_02_diff.jpg")).convert("RGB").resize((1024, 1024)), float)
pl = np.asarray(ImageOps.grayscale(Image.open(os.path.join(SRC, "metal_plate_diff.jpg")).resize((1024, 1024))), float) / 255
rg = np.asarray(ImageOps.grayscale(Image.fromarray(rs.astype("uint8"))), float) / 255
RUST = np.percentile(rg, 30)
mask = np.clip((RUST - rg) * 7, 0, 1)[..., None]                       # the darkest third of the rust photo: there the paint has gone
for n, c in {"paintred": (120, 22, 18), "paintblue": (28, 52, 92), "paintgreen": (40, 70, 44), "paintcream": (175, 165, 130), "paintyellow": (190, 140, 25)}.items():
    paint = (np.array(c, float) * .75 + 70 * .25) * (.8 + .35 * pl[..., None])          # 25% toward grey: old sun-faded paint
    Image.fromarray(np.clip(paint * (1 - mask) + rs * .62 * mask, 0, 255).astype("uint8")).save(os.path.join(OUT, f"{n}_diff.jpg"), quality=92)
    for m in ("nor", "rough"): Image.open(os.path.join(SRC, f"rusty_metal_02_{m}.jpg")).resize((1024, 1024)).save(os.path.join(OUT, f"{n}_{m}.jpg"), quality=92)
    print(n, flush=True)
y = np.linspace(0, 1, 1024)[:, None, None]; streak = np.clip((RUST - rg[..., None]) * 4 + y * .5 - .25, 0, 1)   # rust runs down from the top
tin = np.array((120, 126, 128), float) * (.7 + .5 * pl[..., None])
Image.fromarray(np.clip(tin * (1 - streak * .8) + rs * streak * .8, 0, 255).astype("uint8")).save(os.path.join(OUT, "tin_diff.jpg"), quality=92)
for m in ("nor", "rough"): Image.open(os.path.join(SRC, f"metal_plate_{m}.jpg")).resize((1024, 1024)).save(os.path.join(OUT, f"tin_{m}.jpg"), quality=92)
rub = ImageOps.colorize(ImageOps.autocontrast(ImageOps.grayscale(Image.open(os.path.join(SRC, "brown_leather_diff.jpg")).resize((1024, 1024)))), (10, 10, 10), (52, 50, 48))
rub.save(os.path.join(OUT, "rubber_diff.jpg"), quality=92)
for m in ("nor", "rough"): Image.open(os.path.join(SRC, f"brown_leather_{m}.jpg")).resize((1024, 1024)).save(os.path.join(OUT, f"rubber_{m}.jpg"), quality=92)
print("tin rubber")
