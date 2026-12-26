"""Memory Shop: original faces for the grown-ups who had none that fit the beat (fishermen's pity and eyes down, the husband
glad then lost, two men in the queue). Drawn from nothing on flat skin, laid out for the head mesh Mr. Dunn and Mr. Pike wear
(80376246256247: brows y ~415, eyes y ~525, mouth y ~815, centre x 512). usage: town_faces.py -> assets/roblox/talkfaces/memory-shop/
Upload: town_faces.py --upload (serves the folder on 127.0.0.1 to Studio's upload_image; ids.json beside the pictures)."""
import os, sys, json, re, threading, functools, http.server
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."); D = os.path.abspath(os.path.join(R, "assets/roblox/talkfaces/memory-shop"))
N, K = 1024, 3
WHO = {  # skin, brow ink, iris, brow thickness, age lines
    "F1": ((235, 187, 150), (52, 40, 36), (96, 122, 84), 22, 0.5), "F2": ((235, 187, 150), (92, 62, 40), (112, 78, 48), 26, 0.3),
    "F3": ((235, 187, 150), (168, 164, 160), (88, 120, 146), 28, 1.0), "Husband": ((235, 187, 150), (74, 50, 38), (112, 78, 48), 20, 0.0),
    "QMan": ((124, 84, 60), (34, 24, 22), (74, 48, 34), 22, 0.0), "QOldMan": ((235, 187, 150), (186, 182, 178), (92, 116, 128), 26, 1.0)}
# lid 0 = open, 1 = shut; look = iris down (px); brow = (inner lift, outer lift)
EMO = {"calm": (0.12, 0, (0, 0), "smile_s"), "glad": (0.05, 0, (14, 26), "smile"), "lost": (0.22, 6, (46, -12), "frown"), "pity": (0.2, 4, (44, -8), "frown"),
       "down": (0.62, 30, (36, -10), "flat")}
FACES = [("F1", "pity"), ("F1", "down"), ("F2", "pity"), ("F2", "down"), ("F3", "pity"), ("F3", "down"), ("Husband", "glad"), ("Husband", "lost"), ("QMan", "calm"), ("QOldMan", "calm")]


def bez(p, n=90):
    t = np.linspace(0, 1, n)[:, None]; p = [np.array(q, float) for q in p]
    return p[0] * (1 - t) ** 3 + 3 * p[1] * t * (1 - t) ** 2 + 3 * p[2] * t ** 2 * (1 - t) + p[3] * t ** 3


def brush(d, pts, w0, w1, w2, col):
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        t = i / (n - 1); w = (w0 + (w1 - w0) * t * 2 if t < .5 else w1 + (w2 - w1) * (t - .5) * 2) * K / 2
        d.ellipse([x * K - w, y * K - w, x * K + w, y * K + w], fill=col)


def draw(who, emo):
    skin, ink, iris, bw, age = WHO[who]; lid, look, (bi, bo), mth = EMO[emo]
    im = Image.new("RGB", (N * K, N * K), skin); d = ImageDraw.Draw(im); sh = lambda k: tuple(int(c * k) for c in skin); dark = (44, 30, 30)
    for s in (-1, 1):
        X = lambda x: 512 + s * x                                    # x = distance from the middle
        inn, out = (92, 552), (288, 536)
        up = bez([(X(inn[0]), inn[1]), (X(120), 470), (X(240), 452), (X(out[0]), out[1])]); lo = bez([(X(inn[0]), inn[1]), (X(130), 604), (X(238), 606), (X(out[0]), out[1])])
        lidc = up * (1 - lid) + lo * lid
        shade = Image.new("L", im.size, 0); ImageDraw.Draw(shade).polygon([tuple(q * K) for q in np.vstack([up - [0, 30], lo[::-1] + [0, 14]])], fill=90)
        im.paste(sh(0.8), (0, 0), shade.filter(ImageFilter.GaussianBlur(14 * K / 3)))
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([tuple(q * K) for q in np.vstack([lidc, lo[::-1]])], fill=255)
        e = Image.new("RGB", im.size, (250, 247, 240)); ed = ImageDraw.Draw(e); cx, cy, r = X(184), 532 + look, 50
        for rr, c in ((r, tuple(int(v * .45) for v in iris)), (r - 7, iris), (22, (24, 18, 20))): ed.ellipse([(cx - rr) * K, (cy - rr) * K, (cx + rr) * K, (cy + rr) * K], fill=c)
        ed.ellipse([(cx - 28) * K, (cy - 32) * K, (cx - 6) * K, (cy - 10) * K], fill=(255, 255, 255)); ed.ellipse([(cx + 12) * K, (cy + 12) * K, (cx + 22) * K, (cy + 22) * K], fill=(236, 240, 244))
        im.paste(e, (0, 0), m); d = ImageDraw.Draw(im)
        brush(d, lidc, 9, 17, 12, dark); brush(d, lo[14:-6], 3, 5, 6, sh(0.55))
        if lid > .15: brush(d, up - [0, 7], 2, 5, 3, sh(0.68))
        if age: brush(d, bez([(X(120), 620), (X(160), 640), (X(220), 640), (X(262), 616)]), 1, 4 * age + 1, 1, sh(0.78)); brush(d, bez([(X(140), 700), (X(168), 740), (X(180), 780), (X(172), 818)]), 1, 4 * age + 1, 1, sh(0.8))
        b = bez([(X(84), 432 - bi), (X(140), 406 - bi * .7), (X(230), 396 - bo), (X(306), 428 - bo)]); brush(d, b, bw * .9, bw, bw * .35, ink)
    brush(d, bez([(498, 688), (506, 698), (518, 698), (526, 688)]), 2, 6, 2, sh(0.7))
    lip = sh(0.46); w, c = {"smile": (104, 40), "smile_s": (66, 18), "frown": (70, -22), "flat": (58, -7)}[mth]; y = 806
    brush(d, bez([(512 - w, y), (512 - w * .4, y + c), (512 + w * .4, y + c), (512 + w, y)]), 6, 12, 6, lip)
    return im.resize((N, N), Image.LANCZOS)


if __name__ == "__main__":
    os.makedirs(D, exist_ok=True)
    if "--upload" not in sys.argv:
        s = Image.new("RGB", (5 * 260, 520))
        for i, (w, e) in enumerate(FACES): im = draw(w, e); im.save(os.path.join(D, f"{w}_{e}.png")); s.paste(im.resize((256, 256)), (i % 5 * 260, i // 5 * 260))
        s.save(os.path.join(D, "preview.jpg"), quality=88); print("drawn", len(FACES)); sys.exit()
    sys.path.insert(0, os.path.join(R, "scripts", "roblox")); from studio_mcp import Studio
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    I = os.path.join(D, "ids.json"); ids = json.load(open(I)) if os.path.exists(I) else {}
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=D)); threading.Thread(target=srv.serve_forever, daemon=True).start(); st = Studio(os.environ["REC_STUDIO"], timeout=300)
    try:
        for w, e in FACES:
            n = f"{w}_{e}"
            if n in ids: continue
            t = st.text(st.call("upload_image", {"imagePaths": [f"http://127.0.0.1:{srv.server_address[1]}/{n}.png"]})); m = re.search(r"rbxassetid://(\d+)", t) or re.search(r"\b(\d{9,})\b", t); print(n, m and m.group(1) or t[:200], flush=True)
            if m: ids[n] = "rbxassetid://" + m.group(1); json.dump(ids, open(I, "w"), indent=1)
    finally: st.close(); srv.shutdown()
