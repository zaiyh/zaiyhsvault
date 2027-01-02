"""Our shots under the reference their card names: first, middle and last frame of both. Run it before a shot is built (--ref), and before anything is sent.
  .venv\\Scripts\\python.exe projects/asleep-first/studio/beside.py <frames folder> s5 s8 ...     recorded frames, <folder> under out/asleep-first/ (clip/rec5)
  ... beside.py --ref s15 s19 ...        only the reference pictures, to study before building
  ... beside.py --still <picture> s19    one still of ours under the reference          s12=R07  another reference than the card's
-> out/asleep-first/beside/<shot>.jpg   PRIVATE: has reference frames, never commit. The numbers find big gaps in light; only the eye says it holds."""
import re, sys; from pathlib import Path; from PIL import Image; import numpy as np
V = Path(__file__).resolve().parents[3]; O = V / "out/asleep-first/beside"; W, H = 405, 720
def rows():
    o, f = {}, 0
    for l in open(V / "projects/asleep-first/shots.md", encoding="utf-8"):
        if re.match(r"\| s\d+ \|", l): c = [x.strip() for x in l.strip().strip("|").split("|")]; o[c[0]] = c
    return o
def ref(r):
    f = next(iter(sorted((V / "out").glob(f"*/briefs/refs/{r}.jpg"))), None)
    if not f: return None
    a = Image.open(f).convert("RGB"); w = a.width / 3; return [a.crop((round(w * i), 0, round(w * (i + 1)), a.height)) for i in range(3)]
def put(S, ims, y, name):
    for i, a in enumerate(ims):
        a = a.resize((W, H)); S.paste(a, (i * (W + 8), y)); L = np.asarray(a.resize((90, 160))).astype(float) / 255 @ [.2126, .7152, .0722]
        print(f"  {name:10} {i + 1}/3  mean {L.mean():.2f}  nearly black {100 * (L < .05).mean():3.0f}%  burnt {100 * (L > .95).mean():3.0f}%")
def main():
    a = sys.argv[1:]; C = rows(); only = still = src = None
    if a[:1] == ["--ref"]: only = True; a = a[1:]
    elif a[:1] == ["--still"]: still = Image.open(a[1]).convert("RGB"); a = a[2:]
    elif a: src = V / "out/asleep-first" / a[0]; a = a[1:]
    if not a: sys.exit(__doc__)
    O.mkdir(parents=True, exist_ok=True); bad = []
    if src: T = {l.split()[0]: int(l.split()[-1]) for l in (src / "cuts.txt").read_text().splitlines() if l.strip()}; t = sorted(T.values()); F = sorted(p for p in src.iterdir() if re.fullmatch(r"\D*\d+\.(png|jpg)", p.name))
    for q in a:
        s, _, r = q.partition("="); c = C[s]; r = r or (re.match(r"R\d+", c[13]) or [None])[0]; print(f"{s}  {c[4]}  reference {r or c[13]}  | must be seen: {c[5]}")
        R = ref(r) if r else None
        if not R: bad.append(f"{s} ({r + ': no picture here' if r else c[13]})")
        if only and not R: continue
        S = Image.new("RGB", (3 * (W + 8) - 8, H if only or not R else 2 * H + 10)); y = 0
        if R: put(S, R, 0, r); y = H + 10
        if not only:
            if still: ims = [still]
            else:
                lo = T[s] - t[0]; hi = min([x for x in t if x > T[s]] + [t[0] + len(F)]) - t[0] - 1; ims = [Image.open(F[min(j, len(F) - 1)]).convert("RGB") for j in (lo, (lo + hi) // 2, hi)]
            put(S, ims, y, "ours")
        S.save(O / f"{s}{'_ref' if only else ''}.jpg", quality=88)
    print("->", O)
    if bad: print("NOT COMPARED, find the nearest entry in library/references/index.md and give it as s12=R07:", "; ".join(bad))
main()
