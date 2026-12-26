"""Memory Shop: Mum crying (s52-s57). Her "sad" faces were half-shut eyes under level brows and read as scornful (second review,
2026-12-26). Same eyes, nose and skin as her approved face (Mom_worried.png); only brows, lids, tears and mouth are redrawn.
usage: mum_faces.py -> assets/roblox/talkfaces/memory-shop/Mom_*.png + mum_preview.jpg ; --upload as in town_faces.py"""
import os, sys, json, re, threading, functools, http.server
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from town_faces import bez, R, D
SRC = os.path.join(R, "assets/roblox/talkfaces/eyesdown/Mom_worried.png"); K = 3
FACES = {"weep": (0, "frown"), "weep_talk_0": (0, "small"), "weep_talk_1": (0, "open"), "weep_shut": (1, "frown"), "weep_shut_talk_0": (1, "small"),
         "low": (0, "frown", False), "low_talk": (0, "small", False), "uneasy": (0, "flat", False)}   # Mom_low, Mom_low_talk, Mom_uneasy: the kitchen, before any tears


def stroke(d, pts, w0, w1, w2, col):
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        t = i / (n - 1); w = (w0 + (w1 - w0) * t * 2 if t < .5 else w1 + (w2 - w1) * (t - .5) * 2) * K / 2
        d.ellipse([x * K - w, y * K - w, x * K + w, y * K + w], fill=col)


def draw(shut, mouth, tears=True):
    im = Image.open(SRC).convert("RGB"); W = im.width; assert W == 700; skin = im.getpixel((20, 400)); im = im.resize((W * K, W * K), Image.LANCZOS); d = ImageDraw.Draw(im)
    rect = lambda a, b, c, e: d.rectangle([a * K, b * K, c * K, e * K], fill=skin)
    rect(60, 130, 640, 212)                                       # old brows
    rect(270, 490, 430, 560)                                      # old mouth
    ink, dark, wet, line = (96, 58, 40), (40, 26, 26), (150, 208, 240), (92, 158, 206)
    for s in (-1, 1):
        X = lambda x: 350 + s * x
        stroke(d, bez([(X(66), 158), (X(110), 160), (X(180), 186), (X(236), 214)], 160), 11, 12, 4, ink)   # inner ends up: grief, not anger
        if shut:
            rect(*sorted((X(60), X(256)))[:1], 214, sorted((X(60), X(256)))[1], 384)
            lid = bez([(X(76), 300), (X(116), 346), (X(196), 350), (X(244), 296)], 160); stroke(d, lid, 6, 11, 6, dark)
            for i in (96, 118, 138): x, y = lid[i]; stroke(d, bez([(x, y), (x + s * 5, y + 8), (x + s * 10, y + 13), (x + s * 17, y + 16)], 40), 6, 4, 2, dark)
            ty = 352
        else:
            if tears: stroke(d, bez([(X(92), 352), (X(130), 374), (X(190), 374), (X(226), 348)], 120), 4, 9, 4, wet); ty = 368
        if not tears: continue
        x = X(178)                                                 # one clear tear track each side
        d.polygon([(q[0] * K, q[1] * K) for q in ((x - 5, ty), (x + 5, ty), (x + 8, ty + 74), (x - 8, ty + 74))], fill=wet); d.ellipse([(x - 13) * K, (ty + 60) * K, (x + 13) * K, (ty + 92) * K], fill=wet, outline=line, width=2 * K); d.ellipse([(x - 6) * K, (ty + 68) * K, x * K, (ty + 76) * K], fill=(255, 255, 255))
    if mouth == "flat": stroke(d, bez([(318, 524), (338, 516), (362, 532), (384, 522)], 160), 4, 7, 4, (120, 56, 50))
    elif mouth == "frown": stroke(d, bez([(306, 538), (330, 508), (370, 508), (394, 538)], 160), 5, 9, 5, (120, 56, 50))
    else:
        w, h = (34, 26) if mouth == "small" else (42, 44); d.pieslice([(350 - w) * K, (516 - h * .4) * K, (350 + w) * K, (516 + h * 1.6) * K], 180, 360, fill=(74, 26, 30), outline=dark, width=3 * K)
    return im.resize((W, W), Image.LANCZOS)


if __name__ == "__main__":
    if "--upload" not in sys.argv:
        s = Image.new("RGB", (len(FACES) * 304, 300))
        for i, (n, a) in enumerate(FACES.items()): im = draw(*a); im.save(os.path.join(D, f"Mom_{n}.png")); s.paste(im.resize((300, 300)), (i * 304, 0))
        s.save(os.path.join(D, "mum_preview.jpg"), quality=88); print("drawn", len(FACES)); sys.exit()
    sys.path.insert(0, os.path.join(R, "scripts", "roblox")); from studio_mcp import Studio
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    I = os.path.join(D, "ids.json"); ids = json.load(open(I))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=D)); threading.Thread(target=srv.serve_forever, daemon=True).start(); st = Studio(os.environ["REC_STUDIO"], timeout=300)
    try:
        for e in FACES:
            n = "Mom_" + e
            if n in ids: continue
            t = st.text(st.call("upload_image", {"imagePaths": [f"http://127.0.0.1:{srv.server_address[1]}/{n}.png"]})); m = re.search(r"rbxassetid://(\d+)", t) or re.search(r"\b(\d{9,})\b", t); print(n, m and m.group(1) or t[:200], flush=True)
            if m: ids[n] = "rbxassetid://" + m.group(1); json.dump(ids, open(I, "w"), indent=1)
    finally: st.close(); srv.shutdown()
