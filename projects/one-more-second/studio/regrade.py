"""Grade raw recorded frames offline with the recorder's own polish() (the same maths the recorder runs on each frame),
so a grade can be tried on a whole recording without recording it again (a graded V1 pass takes 11 minutes).
The frames sent to zaiyh still come from a recorder pass with the final grade; this is for tuning and for the diffs.
usage: python projects/one-more-second/studio/regrade.py <raw_dir> <out_dir> <setgrade.json> <set> [step] [KEY=v ...]
"""
import glob, json, os, sys
from PIL import Image
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(root, "scripts", "roblox"))
import studio_rec as R
raw, out, gj, name = sys.argv[1:5]
rest = sys.argv[5:]; step = int(rest[0]) if rest and "=" not in rest[0] else 1
g = json.load(open(gj, encoding="utf-8")).get(name, {})
g.update({k: float(v) for k, v in (x.split("=") for x in rest if "=" in x)})
for k in R._GKEYS: setattr(R, k, float(g.get(k, R._gbase[k])))
os.makedirs(out, exist_ok=True)
for f in glob.glob(os.path.join(out, "*.jpg")): os.remove(f)
fs = sorted(glob.glob(os.path.join(raw, "[0-9]*.jpg")))[::step]
for f in fs: R.polish(Image.open(f).convert("RGB")).save(os.path.join(out, os.path.basename(f)), quality=98, subsampling=0)
print(len(fs), "frames graded with", " ".join(f"{k}={getattr(R, k)}" for k in R._GKEYS))
