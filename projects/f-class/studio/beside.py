"""The chapel stills s5 to s12 under the references on their cards, and the same eight in a row as they are cut. Private: out/ only.
  .venv\\Scripts\\python.exe projects/f-class/studio/beside.py <folder with s5.png .. s12.png>"""
import sys; from pathlib import Path; from PIL import Image
V = Path(__file__).resolve().parents[3]; D = Path(sys.argv[1]); refs = [("R16", 1), ("R34", 1), ("R21", 1), ("R20", 1), ("R02", 2), ("R36", 2), ("R30", 1), ("R26", 1)]; W, H = 450, 800
S = Image.new("RGB", (4 * (W * 2 + 20), 2 * H + 10)); R = Image.new("RGB", (8 * W + 35, H))
for i, (n, k) in enumerate(refs):
    p = next(q for q in (V / f"out/{v}/briefs/refs/{n}.jpg" for v in ("f-class", "asleep-first")) if q.exists()); r = Image.open(p).convert("RGB").crop((k * W, 0, k * W + W, H))
    a = Image.open(D / f"s{i + 5}.png").convert("RGB"); w = a.height * 9 // 16; a = a.crop(((a.width - w) // 2, 0, (a.width + w) // 2, a.height)).resize((W, H), Image.LANCZOS)
    x, y = (i % 4) * (W * 2 + 20), (i // 4) * (H + 10); S.paste(r, (x, y)); S.paste(a, (x + W + 4, y)); R.paste(a, (i * (W + 5), 0))
S.save(D / "chapel_beside_refs_PRIVATE.jpg", quality=92); R.save(D / "chapel_row.jpg", quality=92)
