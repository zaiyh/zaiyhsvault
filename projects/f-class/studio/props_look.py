"""Pictures of the two main props in F Class's own Studio. props_look.py mirror|base|chair ... -> out/f-class/studio_<mode>.jpg (9:16)"""
import io, sys, time; from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path[:0] = [str(V / "library/mesh"), str(V / "scripts/roblox")]
from push import find; from PIL import Image
s = find("f-class"); s.timeout = 60
for m in sys.argv[1:]:
    print(m, s.luau((V / "projects/f-class/studio/props_look.luau").read_text(encoding="utf8").replace("@MODE@", m))); time.sleep(3)
    im = Image.open(io.BytesIO(s.capture("look"))).convert("RGB"); w = round(im.height * (1.25 if m == "base" else 9 / 16)); x = (im.width - w) // 2; im.crop((x, 0, x + w, im.height)).save(V / f"out/f-class/studio_{m}.jpg", quality=93); print(im.size)
s.close()
