"""Our views under reference frames of the SAME KIND OF LIGHT, with measured light for each. Every place, before it is sent (zaiyh 2027-01-01: "You didn't put the references side by side", "it's a different lighted scene, so we got to make sure").
beside.py <SET> <ref>:<frame 0-2>:<view>[:layout] ...   e.g. beside.py CHAPEL R20:1:parents R04:1:cribs:layout R33:1:wide   -> out/f-class/places/<SET>_beside.jpg (private: has reference frames, never commit)
SET "ROUGH" takes shots instead of views (rough_stills/<shot>.jpg).
":layout" = the reference has another light; only its framing counts. A reference is out/*/briefs/refs/<R>.jpg (three frames in a row) or a single frame out/f-class/<R>.jpg"""
import sys; from pathlib import Path; from PIL import Image; import numpy as np
V = Path(__file__).resolve().parents[3]; N, W, H = sys.argv[1], 349, 620; Q = [a.split(":") for a in sys.argv[2:]]; S = Image.new("RGB", (len(Q) * (W + 10) - 10, H * 2 + 10))
def ref(r, i):
    one = V / f"out/f-class/{r}.jpg"
    if one.exists(): return Image.open(one).convert("RGB")
    f = next(iter(sorted((V / "out").glob(f"*/briefs/refs/{r}.jpg"))), None); assert f, f"{r}: no picture, cut one from the video named in library/references/index.md"
    a = Image.open(f).convert("RGB"); w = a.width / 3; return a.crop((round(w * i), 0, round(w * (i + 1)), a.height))
def show(n, a, x, y):
    S.paste(a.resize((W, H)), (x, y)); p = np.asarray(a.resize((270, 480))).astype(float) / 255; L = p @ [.2126, .7152, .0722]; print(f"{n:22} mean {L.mean():.2f}  nearly black {100 * (L < .05).mean():3.0f}%  burnt {100 * (L > .95).mean():3.0f}%  middle {np.median(L):.2f}  contrast {L.std():.3f}  colour {(p.max(2) - p.min(2)).mean():.3f}  detail {(abs(np.diff(L, axis=0))[:, 1:].mean() + abs(np.diff(L, axis=1))[1:].mean()) * 100:.1f}")
for k, q in enumerate(Q): show(q[0] + (" (layout only)" if len(q) > 3 else ""), ref(q[0], int(q[1])), k * (W + 10), 0); show("  ours " + q[2], Image.open(V / (f"out/f-class/rough_stills/{q[2]}.jpg" if N == "ROUGH" else f"out/f-class/places/{N}_{q[2]}.jpg")).convert("RGB"), k * (W + 10), H + 10)
S.save(V / f"out/f-class/places/{N}_beside.jpg", quality=90)
