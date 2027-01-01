"""Stills of a place in F Class's own Studio. place_look.py <SET> <view> ...  -> out/f-class/places/<SET>_<view>.jpg (9:16; a view that starts with "top" or "all" stays wide). Views and people: place_views.luau. Build first: build_world.py <SET>"""
import io, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = Path(__file__).resolve().parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from push import find; from PIL import Image
s = find("f-class"); s.timeout = 12; O = V / "out/f-class/places"; O.mkdir(parents=True, exist_ok=True); src = (D / "place_views.luau").read_text(encoding="utf8")
for i, v in enumerate(sys.argv[2:]):
    print(v, s.luau(src.replace("@SET@", sys.argv[1]).replace("@VIEW@", v))); time.sleep(3 if i == 0 else 1.2)
    for k in range(4):                                                         # Studio's picture sometimes never answers: a fresh link, then again
        try: b = s.capture("place"); break
        except Exception as e:
            print("again", type(e).__name__)
            try: s.close()
            except Exception: pass
            s = find("f-class"); s.timeout = 12
    im = Image.open(io.BytesIO(b)).convert("RGB"); w = im.width if v[:3] in ("top", "all") else round(im.height * 9 / 16); x = (im.width - w) // 2; im.crop((x, 0, x + w, im.height)).save(O / f"{sys.argv[1]}_{v}.jpg", quality=93)
s.close()
