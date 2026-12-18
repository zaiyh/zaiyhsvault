# Station map boards (zaiyh 2026-12-18): one 2048x2048 texture per stop map, drawn from the map builders' stops/<map>.json.
# Top 1792 px = the board face (320 x 280 cm), bottom 256 px = wood for the frame and posts (station_board.py UVs).
# The map area must match AddBoard in game.verse.in: 1880 px (293.75 cm) for 14600 cm across, -2000..7600 cm deep (centre 2800).
# Run: .venv python board_maps.py <stops dir> <out dir>
import json, os, sys, random
from PIL import Image, ImageDraw, ImageFont
STOPS, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
TITLES = dict(farm="FOGGY FARM", gas_station="LAST GAS", camp="CAMP NO-SLEEP", main_street="MAIN STREET", mansion="THE MANSION",
              snow_yard="FROZEN YARD", mine="THE OLD MINE", hospital="ST. MERCY HOSPITAL", cemetery="THE CEMETERY", scrapyard="SCRAPYARD",
              carnival="THE CARNIVAL", ward="THE WARD", nest="HIS NEST")
X0, X1, Y0, Y1 = 84, 1964, 200, 1436             # map area in px
S = (X1 - X0) / 14600.0                          # px per map cm
def px(x, y):                                    # map (x forward, y right) cm -> image px; forward is up
    return X0 + (y + 7300) * S, Y0 + (7600 - x) * S
F = lambda n, b=True: ImageFont.truetype("arialbd.ttf" if b else "arial.ttf", n)
CREAM, INK, RED, YEL = (232, 222, 190), (18, 20, 22), (150, 22, 18), (255, 205, 30)

def wood(d, y0, y1, seed):
    r = random.Random(seed)
    d.rectangle((0, y0, 2048, y1), fill=(74, 50, 32))
    for i in range(90):
        y = r.uniform(y0, y1); c = r.randint(50, 95)
        d.line((0, y, 2048, y + r.uniform(-6, 6)), fill=(c, int(c * .68), int(c * .45)), width=r.randint(1, 4))

for k, title in TITLES.items():
    p = os.path.join(STOPS, k + ".json")
    if not os.path.exists(p):
        print("missing", k); continue
    d = json.load(open(p))
    im = Image.new("RGB", (2048, 2048), (24, 26, 28)); g = ImageDraw.Draw(im)
    # title banner
    g.rectangle((40, 30, 2008, 172), fill=RED)
    g.text((80, 52), "STATION MAP", font=F(46), fill=CREAM)
    g.text((1024, 102), title, font=F(104), fill=CREAM, anchor="mm") if len(title) < 16 else g.text((1100, 102), title, font=F(88), fill=CREAM, anchor="mm")
    # map: ground, grid, rooms, cover
    g.rectangle((X0 - 8, Y0 - 8, X1 + 8, Y1 + 8), fill=(60, 52, 40))
    g.rectangle((X0, Y0, X1, Y1), fill=(40, 46, 40))
    for x in range(-2000, 7600, 1000):
        a, b = px(x, -7300), px(x, 7300); g.line((a, b), fill=(48, 55, 48), width=2)
    for y in range(-7000, 7400, 1000):
        a, b = px(7600, y), px(-2000, y); g.line((a, b), fill=(48, 55, 48), width=2)
    top = os.path.join(STOPS, k + "_top.png")                       # board_render.py: the real map seen from straight above
    if os.path.exists(top):
        from PIL import ImageOps, ImageEnhance
        tp = Image.open(top).convert("RGB")                             # night render -> a printed survey map: lift it, warm it, keep every detail
        tp = ImageOps.autocontrast(tp, cutoff=1.5); g2 = ImageOps.grayscale(tp)
        tp = Image.blend(ImageOps.colorize(ImageOps.autocontrast(g2, cutoff=1), (22, 24, 20), (236, 226, 196)), tp, .35)
        tp = ImageEnhance.Contrast(tp).enhance(1.15)
        a0 = px(7600, -7300); im.paste(tp.resize((X1 - X0, round(9600 * S))), (round(a0[0]), round(a0[1])))
        d = dict(d, houses=[], cover=[])                                # the picture already shows them
    for hx, hy, ex, ey in d.get("houses", []):
        a = px(hx + ex, hy - ey); b = px(hx - ex, hy + ey); g.rectangle((a, b), fill=(58, 62, 56))
    for c in sorted(d["cover"], key=lambda c: c[4]):
        a = px(c[0] + c[2], c[1] - c[3]); b = px(c[0] - c[2], c[1] + c[3])
        g.rectangle((a, b), fill=(205, 196, 168) if c[4] >= 170 else (96, 100, 90))
    # the train, the hopper, you are here
    a = px(-1700, -2400); b = px(-2000, 2400); g.rectangle((a, b), fill=(110, 24, 20), outline=CREAM, width=3)
    g.text(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), "TRAIN", font=F(34), fill=CREAM, anchor="mm")
    hx, hy = px(-1480, 330); g.rectangle((hx - 14, hy - 14, hx + 14, hy + 14), fill=(230, 120, 20))
    g.text((hx + 22, hy - 20), "HOPPER", font=F(30), fill=(240, 140, 40))
    yx, yy = px(-1150, 0); g.ellipse((yx - 18, yy - 18, yx + 18, yy + 18), fill=(230, 30, 30), outline=CREAM, width=4)
    g.text((yx - 26, yy - 30), "YOU ARE HERE", font=F(34), fill=(240, 60, 50), anchor="rs")
    # legend
    g.rectangle((X1 - 470, Y0 + 14, X1 - 14, Y0 + 92), fill=(24, 26, 28))
    g.ellipse((X1 - 455, Y0 + 26, X1 - 401, Y0 + 80), outline=YEL, width=7)
    g.text((X1 - 386, Y0 + 53), "SEEDS ARE IN HERE", font=F(36), fill=YEL, anchor="lm")
    # directions
    lines = [("FIND THE SEEDS.", " They are somewhere inside the YELLOW CIRCLES."),
             ("BRING THEM BACK", " to the HOPPER by the train to get it going again."),
             ("STAY QUIET.", " Crouch. Hide in lockers and under tables. He hears you.")]
    for i, (a, b) in enumerate(lines):
        y = 1466 + i * 106
        g.text((70, y), a, font=F(58), fill=YEL)
        g.text((70 + g.textlength(a, font=F(58)), y + 6), b, font=F(50, False), fill=CREAM)
    g.rectangle((0, 0, 2047, 1791), outline=(10, 10, 10), width=10)
    wood(g, 1792, 2048, k)
    im.save(os.path.join(OUT, "T_Board_%s.png" % k))
    print("board", k)
