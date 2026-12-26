"""Raffle: original faces, drawn from nothing on flat skin for the head mesh Mr. Dunn and Mr. Pike wear (brows y ~415, eyes ~530,
mouth ~810, centre x 512). faces.py draws them all and one preview; faces.py --upload sends them to Studio later (ids.json)."""
import os, sys, json, re, threading, functools, http.server
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
here = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(here, "..", "..", ".."); sys.path[:0] = [here, os.path.join(R, "projects/memory-shop/studio")]
from town_faces import bez, brush, N, K
import shots
D = os.path.abspath(os.path.join(R, "assets/roblox/talkfaces/raffle"))
FAIR, WARM, DEEP = (240, 198, 164), (228, 180, 142), (142, 98, 72)
# skin, brow ink, iris, brow thickness, age lines, eye size (children bigger), lashes, freckles
WHO = {"Boy": (FAIR, (84, 56, 38), (96, 122, 74), 21, 0, 1.14, 0, 1), "Mum": (FAIR, (70, 46, 34), (104, 78, 52), 17, .35, 1.0, 1, 0), "Pike": (WARM, (104, 70, 46), (82, 112, 126), 18, .6, .98, 1, 0),
       "Kid1": (WARM, (96, 64, 42), (92, 116, 128), 17, 0, 1.16, 0, 0), "Kid2": (WARM, (96, 64, 42), (92, 116, 128), 15, 0, 1.2, 1, 0), "RaffleMan": (WARM, (58, 48, 44), (74, 60, 50), 30, .9, .95, 0, 0),
       "School": (DEEP, (34, 24, 22), (70, 46, 34), 20, 0, 1.08, 0, 0), "Child": (FAIR, (52, 40, 36), (84, 100, 122), 17, 0, 1.18, 0, 0), "Win": (FAIR, (88, 64, 46), (92, 104, 96), 22, .5, 1.0, 0, 0),
       "Small": (FAIR, (140, 104, 62), (96, 122, 134), 15, 0, 1.2, 1, 0), "TownA": (WARM, (58, 44, 36), (88, 104, 84), 24, .6, 1.0, 0, 0), "TownB": (DEEP, (34, 24, 22), (70, 46, 34), 20, .3, 1.0, 1, 0), "TownC": (FAIR, (168, 162, 156), (92, 116, 132), 26, 1.0, .96, 0, 0)}
# emotion: lid 0 open .. 1 shut, iris down px, brow (inner lift, outer lift), mouth, extra
EMO = {"calm": (.12, 0, (0, 0), "smile_s", ""), "scared": (-.10, -4, (46, 6), "shut_down", ""), "stunned": (-.14, -2, (34, 22), "o_small", ""), "worried": (.04, 2, (44, -6), "frown", ""), "puzzled": (.10, 0, (6, 34), "side", ""),
       "unsure": (.12, 4, (26, 0), "flat", ""), "guilty": (.34, 20, (44, -10), "frown", ""), "set": (.20, 0, (-22, 12), "flat", ""), "hopeful": (.04, -4, (30, 16), "smile", ""), "smile_talk": (.16, 0, (22, 4), "talk_smile", ""),
       "wistful": (.26, 6, (32, -6), "smile_s", ""), "proud": (.14, 0, (6, 26), "grin", ""), "tired": (.36, 8, (24, -8), "flat", ""), "tired_talk": (.32, 6, (24, -6), "talk", ""), "polite": (.18, 0, (14, 8), "smile", ""),
       "cross": (.18, 0, (-34, 18), "frown", ""), "scream": (-.24, -8, (52, 26), "scream", ""), "tears": (1.0, 0, (40, -8), "smile_shaky", "tears"), "flat": (.24, 0, (0, -2), "flat", ""), "cheerful": (.06, 0, (18, 26), "laugh", ""),
       "cry": (.72, 6, (52, -12), "wail", "tears"), "curious": (-.06, 6, (14, 24), "o_small", ""), "show": (.02, 0, (16, 34), "laugh", ""), "sly": (.34, 0, (-14, 30), "smirk", ""), "solemn": (.30, 12, (14, -4), "flat", "")}


def cast_of(w): return "Pike" if w == "PikeHome" else "Win" if w in ("Win1", "Win2", "Big") else "Town" if w.startswith("Town") else w
def needed():
    out = []
    for s in shots.S:
        for a in s["actors"]:
            f = a["pose"].get("face", "calm"); w = cast_of(a["who"])
            for e in ([f] if isinstance(f, str) else list(f) if isinstance(f, tuple) else [x[1] for x in f]):
                for n in (["TownA", "TownB", "TownC"] if w == "Town" else [w]):
                    if (n, e) not in out: out.append((n, e))
    return sorted(out, key=lambda q: list(WHO).index(q[0]))


def draw(who, emo):
    skin, ink, iris, bw, age, es, lash, freck = WHO[who]; lid, look, (bi, bo), mth, ex = EMO[emo]; im = Image.new("RGB", (N * K, N * K), skin); d = ImageDraw.Draw(im)
    sh = lambda k: tuple(int(c * k) for c in skin); dark = (44, 30, 30); blur = lambda m, r: m.filter(ImageFilter.GaussianBlur(r * K / 3))
    blush = Image.new("L", im.size, 0); q = ImageDraw.Draw(blush)
    for s in (-1, 1): q.ellipse([(512 + s * 236 - 74) * K, 640 * K, (512 + s * 236 + 74) * K, 724 * K], fill=70 if emo not in ("cry", "scream") else 120)
    im.paste((226, 128, 108) if skin != DEEP else (150, 78, 60), (0, 0), blur(blush, 34))
    for s in (-1, 1):
        X = lambda x: 512 + s * x; w = 98 * es; h = 76 * es * (1 + max(0, -lid)); c0 = 190; Y = 540
        a, b = (X(c0 - w), Y + 10), (X(c0 + w), Y - 6); up = bez([a, (X(c0 - w * .68), Y - h), (X(c0 + w * .55), Y - h * 1.12), b]); lo = bez([a, (X(c0 - w * .6), Y + h * .9), (X(c0 + w * .5), Y + h * .86), b]); L = max(0, lid); lidc = up * (1 - L) + lo * L
        shade = Image.new("L", im.size, 0); ImageDraw.Draw(shade).polygon([tuple(p * K) for p in np.vstack([up - [0, 30], lo[::-1] + [0, 14]])], fill=80); im.paste(sh(.82), (0, 0), blur(shade, 14)); d = ImageDraw.Draw(im)
        if L < .97:
            m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([tuple(p * K) for p in np.vstack([lidc, lo[::-1]])], fill=255); e = Image.new("RGB", im.size, (252, 249, 243)); ed = ImageDraw.Draw(e)
            cx, cy = X(c0 - 4), Y - 4 + look; r = (54 if lid >= -.05 else 43) * es
            for rr, c in ((r, tuple(int(v * .42) for v in iris)), (r - 7, iris), (r * .45, (24, 18, 20))): ed.ellipse([(cx - rr) * K, (cy - rr) * K, (cx + rr) * K, (cy + rr) * K], fill=c)
            ed.ellipse([(cx - .55 * r) * K, (cy - .66 * r) * K, (cx - .06 * r) * K, (cy - .17 * r) * K], fill=(255, 255, 255)); ed.ellipse([(cx + .22 * r) * K, (cy + .25 * r) * K, (cx + .44 * r) * K, (cy + .47 * r) * K], fill=(238, 242, 246)); im.paste(e, (0, 0), m); d = ImageDraw.Draw(im)
        brush(d, lidc, 8, 18, 12, dark); brush(d, lo[14:-6], 3, 5, 6, sh(.55))
        if .15 < L < .97: brush(d, up - [0, 7], 2, 5, 3, sh(.7))
        if lash: brush(d, bez([tuple(lidc[-1]), tuple(lidc[-1] + [s * 12, -5]), tuple(lidc[-1] + [s * 20, -14]), tuple(lidc[-1] + [s * 27, -26])]), 12, 8, 2, dark)
        if age: brush(d, bez([(X(120), 628), (X(160), 648), (X(220), 648), (X(262), 624)]), 1, 4 * age + 1, 1, sh(.8)); brush(d, bez([(X(140), 706), (X(168), 744), (X(180), 782), (X(172), 818)]), 1, 4 * age + 1, 1, sh(.82))
        l0 = 12 * (es - 1) * 5; brush(d, bez([(X(84), 428 - bi - l0), (X(140), 402 - bi * .7 - l0), (X(230), 392 - bo - l0), (X(306), 424 - bo - l0)]), bw * .9, bw, bw * .35, ink)
        if ex == "tears":
            for dx, y1 in ((-34, 770), (44, 728)): p = bez([(X(c0 + dx), Y + h * .74), (X(c0 + dx + 6), 640), (X(c0 + dx + 2), 690), (X(c0 + dx + 8), y1)]); brush(d, p, 9, 15, 20, (196, 224, 240)); brush(d, p[8:-8] + [-3, 0], 3, 5, 6, (240, 250, 255))
        if freck:
            for i, (fx, fy) in enumerate(((148, 662), (178, 682), (210, 660), (240, 688), (196, 712))): d.ellipse([(X(fx) - 5) * K, (fy - 5) * K, (X(fx) + 5) * K, (fy + 5) * K], fill=sh(.84))
    brush(d, bez([(498, 688), (506, 699), (518, 699), (526, 688)]), 2, 6, 2, sh(.7)); lip, y = sh(.44), 808
    def line(w, c, dx=0, y0=0, y1=0): brush(d, bez([(512 + dx - w, y + y0), (512 + dx - w * .4, y + c), (512 + dx + w * .4, y + c), (512 + dx + w, y + y1)]), 6, 13, 6, lip)
    def mouth(w, up, dn, teeth, tongue=True, lift=0):                                       # open mouth: corners at +-w, lip up above, jaw dn below
        t, b = bez([(512 - w, y - lift), (512 - w * .55, y - up), (512 + w * .55, y - up), (512 + w, y - lift)]), bez([(512 - w, y - lift), (512 - w * .8, y + dn), (512 + w * .8, y + dn), (512 + w, y - lift)]); poly = [tuple(p * K) for p in np.vstack([t, b[::-1]])]
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(poly, fill=255); e = Image.new("RGB", im.size, (74, 26, 30)); ed = ImageDraw.Draw(e); mid = float(t[45][1])
        if tongue: ed.ellipse([(512 - w * .6) * K, (y + dn * .30) * K, (512 + w * .6) * K, (y + dn * 1.25) * K], fill=(196, 92, 92))
        if teeth: ed.rectangle([(512 - w) * K, (mid - 26) * K, (512 + w) * K, (mid + teeth) * K], fill=(250, 248, 242))
        im.paste(e, (0, 0), m); dd = ImageDraw.Draw(im); brush(dd, t, 7, 12, 7, lip); brush(dd, b, 7, 11, 7, lip)
    {"smile": lambda: line(100, 38), "smile_s": lambda: line(64, 18), "smile_shaky": lambda: line(78, 24), "frown": lambda: line(68, -24), "flat": lambda: line(56, -4), "shut_down": lambda: line(48, -16), "side": lambda: line(46, -8, 16, 6, -10), "smirk": lambda: line(76, 16, 14, 8, -26),
     "o_small": lambda: mouth(34, 30, 44, 0, False), "talk": lambda: mouth(56, 20, 46, 12), "talk_smile": lambda: mouth(84, -4, 62, 18, True, 12), "grin": lambda: mouth(112, -10, 74, 30, True, 20), "laugh": lambda: mouth(104, -4, 104, 24, True, 14), "scream": lambda: mouth(84, 78, 136, 22), "wail": lambda: mouth(88, 48, 86, 18)}[mth]()
    return im.resize((N, N), Image.LANCZOS)


def send(folder, names):                                          # to Roblox, through Studio (only when Studio is ours): ids.json beside the pictures
    sys.path.insert(0, os.path.join(R, "scripts", "roblox")); from studio_mcp import Studio
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    I = os.path.join(folder, "ids.json"); ids = json.load(open(I)) if os.path.exists(I) else {}
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=folder)); threading.Thread(target=srv.serve_forever, daemon=True).start(); st = Studio(os.environ["REC_STUDIO"], timeout=300)
    try:
        for n in names:
            if n in ids: continue
            t = st.text(st.call("upload_image", {"imagePaths": [f"http://127.0.0.1:{srv.server_address[1]}/{n}.png"]})); m = re.search(r"rbxassetid://(\d+)", t) or re.search(r"\b(\d{9,})\b", t); print(n, m and m.group(1) or t[:200], flush=True)
            if m: ids[n] = "rbxassetid://" + m.group(1); json.dump(ids, open(I, "w"), indent=1)
    finally: st.close(); srv.shutdown()


if __name__ == "__main__":
    os.makedirs(D, exist_ok=True); F = needed()
    if "--upload" not in sys.argv:
        from concurrent.futures import ThreadPoolExecutor
        def one(q): im = draw(*q); im.save(os.path.join(D, f"{q[0]}_{q[1]}.png"), optimize=True); return im.crop((112, 300, 912, 1000)).resize((200, 175), Image.LANCZOS)
        ims = list(ThreadPoolExecutor(4).map(one, F)); c = 9; s = Image.new("RGB", (c * 204, -(-len(F) // c) * 196), "white"); dd = ImageDraw.Draw(s)
        for i, (q, im) in enumerate(zip(F, ims)): s.paste(im, (i % c * 204, i // c * 196 + 18)); dd.text((i % c * 204 + 4, i // c * 196 + 4), f"{q[0]} {q[1]}", fill=(20, 20, 20))
        s.save(os.path.join(D, "preview.jpg"), quality=88); print("drawn", len(F), s.size); sys.exit()
    send(D, [f"{w}_{e}" for w, e in F])
