"""Stills under reference frames with one set of numbers for both.   under.py <out name> R20:1=<picture> ...   (frame 0-2 of a three-frame picture; picture = a path or a tk number of the last take.py)
-> out/f-class/clip1/<name>_PRIVATE.jpg (reference frames on top: private, never commit). under.py refs R20 R21 ... = only the references, all three frames."""
import sys; from pathlib import Path; import numpy as np; from PIL import Image, ImageDraw
V = Path(__file__).resolve().parents[3]; O = V / "out/f-class/clip1"; W, H = 400, 711
def ref(r, i):
    f = next(iter(sorted((V / "out").glob(f"*/briefs/refs/{r}.jpg")))); a = Image.open(f).convert("RGB"); w = a.width / 3; return a.crop((round(w * i), 0, round(w * (i + 1)), a.height))
def ours(p):
    a = Image.open(O / f"tk{p}.png" if p.isdigit() else p).convert("RGB"); w = a.height * 9 // 16; return a.crop(((a.width - w) // 2, 0, (a.width + w) // 2, a.height))
def nums(a):
    p = np.asarray(a.resize((270, 480), Image.LANCZOS)).astype(float) / 255; L = p @ [.2126, .7152, .0722]; mx, mn = p.max(2), p.min(2); c = mx - mn; col = c > .06; warm = col & (p[..., 0] > p[..., 2]); cold = col & (p[..., 2] >= p[..., 0]); vio = cold & (p[..., 0] > p[..., 1] + .03)
    wh = (np.asarray(a.resize((135, 240))).min(2) >= 235).mean(); return dict(mean=L.mean(), contrast=L.std(), warm=warm.mean() * 100, cold=cold.mean() * 100, violet=vio.mean() * 100, dark=(L < .1).mean() * 100, white=wh * 100)
def say(n, a): d = nums(a); t = f"mean {d['mean']:.2f} con {d['contrast']:.2f} warm {d['warm']:.0f} cold {d['cold']:.0f} vio {d['violet']:.0f} dark {d['dark']:.0f} white {d['white']:.1f}"; print(f"{n:14} {t}"); return t
if __name__ == "__main__":
    n, *Q = sys.argv[1:]; P = [[(f"{r} {i}", ref(r, i)) for i in range(3)] for r in Q] if n == "refs" else [[(q.split("=")[0], ref(*(lambda x: (x[0], int(x[1])))(q.split("=")[0].split(":")))), ("ours " + q.split("=")[1], ours(q.split("=")[1]))] for q in Q]
    S = Image.new("RGB", (len(P) * (W + 8), len(P[0]) * (H + 26)), (0, 0, 0)); D = ImageDraw.Draw(S)
    for x, col in enumerate(P):
        for y, (k, a) in enumerate(col): t = say(k, a); S.paste(a.resize((W, H), Image.LANCZOS), (x * (W + 8), y * (H + 26))); D.text((x * (W + 8) + 4, y * (H + 26) + H + 6), k.split("\\")[-1][-16:] + "  " + t, fill=(255, 255, 255))
    S.save(O / f"{n}_PRIVATE.jpg", quality=90)
