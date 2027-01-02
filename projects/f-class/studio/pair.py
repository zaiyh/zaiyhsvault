"""One shot beside one reference, big: his frame on the left, ours on the right, each 900 x 1600. Private, for out/ only.
  .venv\\Scripts\\python.exe projects/f-class/studio/pair.py <out.jpg> <reference>:<frame 0-2> <our picture>   prints the colour of named patches too: [x,y,w,h in hundredths of the frame ...]"""
import sys; from pathlib import Path; from PIL import Image
V = Path(__file__).resolve().parents[3]; out, ref, our = sys.argv[1:4]; n, i = ref.split(":")
R = Image.open(V / f"out/f-class/briefs/refs/{n}.jpg").convert("RGB"); R = R.crop((int(i) * 450, 0, int(i) * 450 + 450, 800))
a = Image.open(our).convert("RGB"); w = a.height * 9 // 16; a = a.crop(((a.width - w) // 2, 0, (a.width + w) // 2, a.height)); S = Image.new("RGB", (1820, 1600))
for k, p in enumerate((R, a)): S.paste(p.resize((900, 1600), Image.LANCZOS), (k * 920, 0))
S.save(out, quality=92)
for q in sys.argv[4:]:
    who, x, y = q.split(","); p = (R, a)[who[0] == "o"]; x, y = int(x) * p.width // 100, int(y) * p.height // 100; d = p.width // 60
    print(q, tuple(int(v) for v in p.crop((x - d, y - d, x + d, y + d)).resize((1, 1), Image.BOX).getpixel((0, 0))))
