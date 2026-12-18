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
    im = Image.open(os.path.join(SRC, f"{src}_diff.jpg")).convert("RGB")
    if grad: g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1); im = ImageOps.colorize(g, grad[0], grad[1])
    if k != 1: im = ImageEnhance.Brightness(im).enhance(k)
    im.save(os.path.join(OUT, f"{n}_diff.jpg"), quality=92)
    for m in ("nor", "rough"): Image.open(os.path.join(SRC, f"{src}_{m}.jpg")).save(os.path.join(OUT, f"{n}_{m}.jpg"), quality=92)
    print(n, flush=True)
