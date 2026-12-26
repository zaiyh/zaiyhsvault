"""Raffle: the clothes, drawn on Roblox's shirt/pants template with scripts/roblox/make_clothing.py and a few extra details
(patch pockets, cape edge, toggles, sash, pyjama piping). clothes.py draws them and a preview; clothes.py --upload sends them later."""
import os, sys, json
import numpy as np
from PIL import Image, ImageDraw
here = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(here, "..", "..", "..")); sys.path.insert(0, os.path.join(R, "scripts", "roblox"))
import make_clothing as mk
D = os.path.join(R, "assets/roblox/clothing/raffle"); W, H = mk.W, mk.H; V, U = np.mgrid[0:H, 0:W].astype(np.float32)
rgb = mk.rgb; T, L = mk.TORSO, mk.LIMB


def box(im, face, u0, v0, u1, v1, col=None, k=1.0, side=None):              # a panel on one side of a part, 0..1 inside that side
    x, y, w, h = (*L[side][face], 64, 128) if side else T[face]; s = np.s_[int(y + v0 * h):int(y + v1 * h), int(x + u0 * w):int(x + u1 * w)]
    g = im[s][..., :3]; im[s][..., :3] = (rgb(col) * (0.94 + 0.06 * g / max(g.mean(), .01)) if col else g) * k; im[s][..., 3] = 1
def rim(im, face, u0, v0, u1, v1, col, side=None, t=0.012):
    for a in ((u0, v0, u1, v0 + t), (u0, v1 - t, u1, v1), (u0, v0, u0 + t, v1), (u1 - t, v0, u1, v1)): box(im, face, *a, col, side=side)
def allround(im, v0, v1, col=None, k=1.0):
    for f in "FBRL": box(im, f, 0, v0, 1, v1, col, k)
def sleeves(im, v0, v1, col=None, k=1.0):
    for s in "LR":
        for f in "FoBi": box(im, f, 0, v0, 1, v1, col, k, side=s)


def anorak():
    c = "#2c4a3a"; im = mk.shirt({"kind": "hoodie", "color": c, "color2": "#2c4a3a"}); box(im, "F", .47, 0, .53, 1, "#1f362b"); box(im, "F", .492, 0, .508, 1, "#8f9a94")   # flap and zip
    for u in (.08, .60): box(im, "F", u, .56, u + .32, .86, "#294537"); rim(im, "F", u, .56, u + .32, .86, "#1d3329"); box(im, "F", u, .56, u + .32, .64, "#24402f")          # two flap pockets
    for v in (.2, .42): box(im, "F", .42, v, .58, v + .035, "#c9b58a")                                                                                                          # toggles
    sleeves(im, .90, 1, "#1f362b"); allround(im, .95, 1, "#1f362b"); return im
def coat(gown=False):
    c = "#cf9f36"; im = mk.shirt({"kind": "buttonup", "color": c, "color2": "#5a3c1e"}); box(im, "F", .5, 0, .515, 1, "#9a7220")
    for u in (.05, .61): box(im, "F", u, .54, u + .34, .92, "#c4932c"); rim(im, "F", u, .54, u + .34, .92, "#94701f", t=.016); box(im, "F", u, .54, u + .34, .60, "#b28325")       # two big patch pockets
    for s, u in ((-1, .30), (1, .53)): box(im, "F", u, 0, u + .17, .16, "#b98a28"); rim(im, "F", u, 0, u + .17, .16, "#94701f")                                                        # collar
    sleeves(im, .86, .98, "#b98a28"); allround(im, .93, .96, k=.86)
    if gown: box(im, "F", .36, 0, .64, .22, "#e9ecf2"); box(im, "F", .47, .0, .53, .22, "#d6dbe6")
    return im
def cape(scarf=False):
    c = "#7d838b"; im = mk.shirt({"kind": "buttonup", "color": c, "color2": "#53585f"}); allround(im, .0, .30, k=1.05); allround(im, .29, .31, "#5b6068"); allround(im, .93, .96, "#5b6068")   # shoulder yoke, hem
    for v in (.4, .6, .8): box(im, "F", .44, v, .60, v + .03, "#4c5057")
    sleeves(im, .0, .24, k=1.05); sleeves(im, .235, .255, "#5b6068"); sleeves(im, .93, .95, "#5b6068")
    if scarf: allround(im, 0, .13, "#74386a"); box(im, "F", .60, .1, .78, .62, "#74386a"); [box(im, "F", .60, v, .78, v + .025, "#5a2a52") for v in (.2, .34, .48, .59)]
    return im
def showman():
    im = mk.shirt({"kind": "suit", "color": "#3a3246", "shirt": "#f4f0e6", "tie": "#2a2430"}); y, x = V - T["F"][1], U - T["F"][0]
    for f, sg in (("F", 1), ("B", -1)):
        x0, y0, w, h = T[f]; u, v = (U - x0) / w, (V - y0) / h; m = (u >= 0) & (u < 1) & (v >= 0) & (v < 1) & (np.abs((u if sg > 0 else 1 - u) - v * .9 - .03) < .12); im[m, :3] = rgb("#a83a40") * (1 - .15 * (np.abs((u if sg > 0 else 1 - u) - v * .9 - .03)[m] > .1))[:, None]
    return im
def pyjama(col, dark, top="buttonup"):
    im = mk.shirt({"kind": top, "color": col, "color2": "#ffffff"}); [box(im, "F", u, 0, u + .012, 1, dark) for u in (.46, .55)]; sleeves(im, .93, .96, dark); allround(im, .95, .98, dark); box(im, "F", .62, .2, .84, .42, k=.96); rim(im, "F", .62, .2, .84, .42, dark); return im
def gown():
    im = mk.shirt({"kind": "buttonup", "color": "#f2cc3a", "color2": "#f2cc3a"}); box(im, "F", .38, 0, .62, .34, "#fbf3dc"); allround(im, .62, .71, "#d4a81f"); box(im, "F", .42, .60, .54, .74, "#c4981a"); box(im, "F", .44, .72, .49, .98, "#d4a81f"); sleeves(im, .86, 1, "#fae38a")
    for u in (.30, .62): box(im, "F", u, 0, u + .08, .62, "#fae38a")
    return im
def plain(kind, col, **k): return mk.shirt({"kind": kind, "color": col, **k})
P = lambda kind, col, shoes="#3a2a20", **k: mk.pants({"kind": kind, "color": col, "shoes": shoes, "sole": "#2a201a", "shoeStyle": "boot", **k})
SETS = {"boy": (anorak, lambda: P("jeans", "#46506a")), "boy_pj": (anorak, lambda: P("slacks", "#7f93b8", "#c9bba4")), "mum": (coat, lambda: P("slacks", "#5c5866")), "mum_night": (lambda: coat(True), lambda: P("slacks", "#e4e8f0", "#c9bba4")),
        "pike": (lambda: cape(True), lambda: P("slacks", "#565560")), "pike_gown": (gown, lambda: P("slacks", "#f2cc3a", "#e8dcc0")), "kid": (cape, lambda: P("jeans", "#59606e")), "kid_pj": (lambda: pyjama("#f4d03c", "#c99a1a"), lambda: P("slacks", "#f4d03c", "#e8dcc0")),
        "town": (cape, lambda: P("slacks", "#5a5862")), "town2": (cape, lambda: P("slacks", "#4c4a46")), "raffleman": (showman, lambda: P("slacks", "#2a2830", "#1a181c")),
        "win1": (lambda: plain("sweater", "#6f7a8a"), lambda: P("slacks", "#474a54")), "win2": (lambda: plain("buttonup", "#92757c", color2="#e8dccf"), lambda: P("slacks", "#554e5c")), "big": (lambda: plain("sweater", "#688480"), lambda: P("jeans", "#4e5264")), "small": (lambda: plain("hoodie", "#8a86a4", color2="#e8e4ee"), lambda: P("jeans", "#59607a"))}


def figure(sh, pa, b=False):                                                   # a flat front (or back) view, for the preview only
    im = Image.new("RGBA", (260, 260), (236, 234, 230, 255)); f = "B" if b else "F"
    def cut(a, x, y, w, h): return Image.fromarray((np.clip(a[y:y + h, x:x + w], 0, 1) * 255).astype(np.uint8), "RGBA")
    for s, x in (("R", 66), ("L", 130)) if not b else (("L", 66), ("R", 130)): c = cut(pa, *L[s][f], 64, 128); im.paste(c, (x, 130), c)
    for a in (pa, sh): c = cut(a, *T[f]); im.paste(c, (66, 2), c)
    for s, x in (("R", 2), ("L", 194)) if not b else (("L", 2), ("R", 194)): c = cut(sh, *L[s][f], 64, 128); im.paste(c, (x, 2), c)
    return im.convert("RGB").resize((170, 170), Image.LANCZOS)


if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    if "--upload" not in sys.argv:
        n = len(SETS); s = Image.new("RGB", (8 * 178, 2 * 372), "white"); d = ImageDraw.Draw(s)
        for i, (k, (a, b)) in enumerate(SETS.items()):
            sh, pa = a(), b(); mk.save(sh, os.path.join(D, k + "_shirt.png")); mk.save(pa, os.path.join(D, k + "_pants.png")); x, y = i % 8 * 178, i // 8 * 372
            d.text((x + 4, y + 3), k, fill=(20, 20, 20)); s.paste(figure(sh, pa), (x + 2, y + 18)); s.paste(figure(sh, pa, True), (x + 2, y + 194))
        s.save(os.path.join(D, "preview.jpg"), quality=88); print("drawn", n); sys.exit()
    from faces import send; send(D, sorted(f[:-4] for f in os.listdir(D) if f.endswith(".png")))
