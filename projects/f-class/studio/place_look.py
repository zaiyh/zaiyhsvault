"""Stills of a place in F Class's own Studio. place_look.py <SET> <view> ...  -> out/f-class/places/<SET>_<view>.jpg (9:16; a view that starts with "top" or "all" stays wide) and <SET>_sheet.jpg. Views and people: place_views.luau. Build first: build_world.py <SET>"""
import io, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; D = Path(__file__).resolve().parent; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from push import find; from PIL import Image
O = V / "out/f-class/places"; O.mkdir(parents=True, exist_ok=True); src = (D / "place_views.luau").read_text(encoding="utf8"); N, s, VS = sys.argv[1], None, sys.argv[2:]
for i, v in enumerate(VS):
    for k in range(4):                                                         # Studio sometimes never answers: a fresh link, then the whole view again
        try:
            if s is None: s = find("f-class"); s.timeout = 12
            s.luau(src.replace("@SET@", N).replace("@VIEW@", v)); time.sleep(3 if i == 0 or k else 1.2); b = s.capture("place"); break
        except Exception as e:
            print(v, "again:", type(e).__name__, str(e)[-160:], flush=True)
            try: s and s.close()
            except Exception: pass
            s = None
    else: sys.exit(f"{v}: no picture after 4 tries")
    im = Image.open(io.BytesIO(b)).convert("RGB")
    if max(hi - lo for lo, hi in im.resize((64, 36)).getextrema()) < 12: sys.exit(f"{v}: BLANK picture. Studio is minimized: run scripts/roblox/studio_behind.ps1")
    w = im.width if v[:3] in ("top", "all") else round(im.height * 9 / 16); x = (im.width - w) // 2; im.crop((x, 0, x + w, im.height)).save(O / f"{N}_{v}.jpg", quality=93); print(v, "ok", flush=True)
s.close(); n = [Image.open(O / f"{N}_{v}.jpg") for v in VS if v[:3] not in ("top", "all")]
if n:
    w, h = n[0].size; S = Image.new("RGB", (w * len(n), h)); [S.paste(a, (i * w, 0)) for i, a in enumerate(n)]; S.thumbnail((2400, 1100)); S.save(O / f"{N}_sheet.jpg", quality=90)
