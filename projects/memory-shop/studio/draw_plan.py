"""Draws projects/memory-shop/town-plan.jpg from library/sets/tern_bay/plots.py (x east, z north, studs; sea south)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.abspath(os.path.join(here, "..", "..", ".."))
sys.path.insert(0, os.path.join(root, "library", "sets", "tern_bay"))
import plots as PL

S = 2.0; W, H = 1100, 1420; TOP = 110
X0, Z1 = -275, 420                                     # left edge x, top edge z
im = Image.new("RGB", (W, H), (206, 222, 190)); d = ImageDraw.Draw(im)


def f(n, b=True):
    try: return ImageFont.truetype("arialbd.ttf" if b else "arial.ttf", n)
    except OSError: return ImageFont.load_default()


F, Fs, Fb, Ft = f(17), f(13), f(26), f(11, False)
def pt(x, z): return ((x - X0) * S, TOP + (Z1 - z) * S)
def rect(x0, x1, z0, z1, c, o=None, w=1): d.rectangle([pt(x0, z1), pt(x1, z0)], fill=c, outline=o, width=w)
def blob(x, z, rx, rz, c): d.ellipse([pt(x - rx, z + rz), pt(x + rx, z - rz)], fill=c)
def line(ps, w, c): d.line([pt(*p) for p in ps], fill=c, width=max(1, int(w * S)), joint="curve")
def lab(x, z, t, c=(40, 40, 44), ff=None, bg=None):
    p = pt(x, z); ff = ff or Fs
    if bg: d.rectangle([p[0] - 3, p[1] - 2, p[0] + d.textlength(t, font=ff) + 3, p[1] + ff.size + 3], fill=bg)
    d.text(p, t, fill=c, font=ff)


sea, sand, grass, bank, stone, cob = (112, 168, 196), (226, 210, 160), (206, 222, 190), (186, 208, 166), (176, 172, 164), (150, 142, 132)
rect(-275, 275, -230, 0, sea)                           # the bay
rect(-275, 275, 26, 66, bank); rect(-275, 275, 200, 216, bank); rect(-275, 275, 300, 316, bank)   # the three grass banks
d.polygon([pt(-275, 26), pt(-120, 26), pt(-120, -6), pt(-190, -40), pt(-275, -60)], fill=sand)   # beach
rect(-120, 170, 0, 26, stone)                           # quay
for x, z, rx, rz in [(-262, 200, 40, 230), (0, 410, 290, 34), (262, 300, 34, 130)]: blob(x, z, rx, rz, (128, 160, 118))   # hills
d.polygon([pt(170, 60), pt(275, 80), pt(275, -200), pt(232, -196), pt(222, -120), pt(196, -30), pt(170, 0)], fill=(150, 150, 138))   # headland
blob(246, -90, 18, 60, (128, 160, 118))
line([(172, -12), (150, -60), (112, -108)], 6, (132, 130, 124))   # breakwater
line([(0, 14), (0, 206)], 16, cob); line([(0, 200), (0, 232)], 10, (170, 164, 150))   # Shop Street, the steps
line([(-140, 237), (140, 237)], 12, cob); line([(-130, 70), (-12, 70)], 4, (190, 184, 170)); line([(12, 70), (130, 70)], 4, (190, 184, 170))
line([(60, 243), (60, 338)], 3, (190, 176, 150)); line([(-60, 340), (100, 340)], 5, (190, 176, 150))
rect(-140, -84, 324, 372, (176, 200, 140), (110, 130, 90))   # allotments
for x, z in [(-200, 120), (-215, 150), (-190, 160), (150, 130), (165, 150), (-170, 330), (140, 330), (160, 352), (120, 400), (-100, 395)]:
    blob(x, z, 9, 9, (96, 136, 96))                       # tree clumps
for x, z in [(-90, 46), (-60, 50), (70, 44), (110, 50), (-150, 208), (150, 208)]: blob(x, z, 6, 5, (120, 156, 104))
P = PL.PIER
rect(P["x0"], P["x1"], P["z0"], 0, (156, 122, 86), (60, 44, 30)); h = P["head"]; rect(h[0], h[1], h[2], h[3], (156, 122, 86), (60, 44, 30))
for x, z, t in PL.BOATS:
    big = t == "trawler"; rect(x - (9 if big else 5), x + (9 if big else 5), z - (4 if big else 2), z + (4 if big else 2), (70, 140, 140) if big else (240, 240, 232), (40, 40, 40))
e = PL.EMPTY_MOORING; q = pt(*e); d.rectangle([q[0] - 10, q[1] - 5, q[0] + 10, q[1] + 5], outline=(200, 40, 40), width=2)
col = dict(shop=(214, 178, 112), home=(244, 240, 228), story=(120, 170, 226), com=(160, 160, 186), shed=(150, 126, 100))
for p in PL.PLOTS:
    wx, wz = (p["d"], p["w"]) if p["face"] in "EW" else (p["w"], p["d"])
    rect(p["x"] - wx / 2, p["x"] + wx / 2, p["z"] - wz / 2, p["z"] + wz / 2, col[p["kind"]], (40, 40, 40), 2 if p["kind"] == "story" else 1)
for x in [-126, -100, -74, -48, -22, 22, 48, 74]: rect(x - 10, x + 10, 260, 296, None, (120, 140, 100))    # back gardens
rect(98, 142, 260, 298, None, (60, 100, 170), 2)
c = pt(*PL.CLOCK); d.ellipse([c[0] - 7, c[1] - 7, c[0] + 7, c[1] + 7], fill=(250, 240, 200), outline=(30, 30, 30), width=2)
l = pt(*PL.LIGHTHOUSE); d.ellipse([l[0] - 8, l[1] - 8, l[0] + 8, l[1] + 8], fill=(250, 250, 250), outline=(30, 30, 30), width=2)
B = (236, 240, 228)
lab(-268, -150, "THE BAY", (240, 248, 252), Fb); lab(-262, -22, "beach", (120, 100, 50), F)
lab(-112, 4, "THE QUAY", (40, 40, 44), F); lab(50, -74, "pier", bg=B); lab(-2, -36, "EMPTY MOORING", (170, 30, 30), bg=B)
lab(4, 2, "clock", bg=B); lab(66, 28, "fishermen", bg=B); lab(-92, 28, "fish market", bg=B); lab(126, 28, "boat sheds", bg=B)
lab(202, -186, "lighthouse", bg=B); lab(186, 30, "headland", (60, 60, 50), F); lab(120, -70, "breakwater", bg=B)
lab(-268, 44, "grass bank, paths, washing lines (the ride down)", (40, 80, 40)); lab(-150, 92, "SEA ROW (homes)", bg=B); lab(40, 92, "SEA ROW", bg=B)
lab(30, 160, "SHOP STREET", (40, 40, 44), F, B); lab(-118, 140, "DUNN'S", (20, 60, 140), F, B); lab(30, 140, "wool shop", bg=B)
lab(-268, 244, "HIGH ROW (homes both sides)", bg=B); lab(146, 262, "THE BOY'S HOUSE", (20, 60, 140), F, B); lab(146, 292, "DAD'S SHED", (20, 60, 140), F, B)
lab(-30, 398, "hills and pines", (30, 70, 30), F); lab(-134, 386, "allotments", bg=B); lab(-28, 380, "chapel + bell tower", bg=B); lab(90, 372, "HILL ROW", bg=B)
lab(-268, 306, "bank", (40, 80, 40)); lab(-268, 204, "bank + steps", (40, 80, 40))
d.rectangle([0, 0, W, TOP], fill=B)
d.text((20, 8), "TERN BAY: Memory Shop's town (plan on paper, not built yet)", fill=(20, 20, 24), font=Fb)
d.text((20, 44), "The town steps up from the bay in three flat terraces. Sea at the bottom, hills at the top. North is up.", fill=(40, 40, 44), font=F)
d.text((20, 66), "Tan = shops, white = homes, blue = story places, grey-blue = communal, brown = sheds. Red box = the empty mooring.", fill=(40, 40, 44), font=F)
d.text((20, 88), "Shop Street is 16 studs wide with 3 of pavement each side. A person is 5 studs tall. Grid not shown.", fill=(40, 40, 44), font=F)
out = os.path.join(root, "projects", "memory-shop", "town-plan.jpg"); im.save(out, quality=88); print(out, im.size, len(PL.PLOTS), "plots")
