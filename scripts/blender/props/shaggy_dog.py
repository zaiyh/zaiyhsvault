"""The brothers' dog in Asleep First: biscuit_fur's bones and joints in a long grey-brown coat (bearded collie photos, Wikimedia Commons): white-grey beard, blaze, chest and paws, fringe over the brow, no collar (he wears the badge).
  blender -b -P scripts/blender/props/shaggy_dog.py      -> library/props/af_dog/af_dog_vc.npz + joints.json   (same part names and joints as biscuit_fur, so its poses fit)"""
import sys, math, bpy; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import biscuit_fur as B; from biscuit_fur import C, V, mix, N3
ROOT = Path(__file__).resolve().parents[3]; B.NAME, B.COLLAR = "af_dog", None
B.CREAM, B.GOLD, B.RUST, B.PALE = C(154, 130, 108), C(110, 89, 74), C(82, 63, 53), C(220, 208, 192)
cl = lambda x: min(1, max(0, x))
def shag(part, p, n):                                                    # how much longer than Biscuit's the coat is, place by place
    if part == "body": return 1.45 + .95 * cl((1.0 - p.z) / .25) + .35 * cl((-.5 - p.y) / .2)
    if part.startswith("leg"): return 1.25 + .75 * cl((p.z - .25) / .4)
    if part.startswith("ear"): return 1.55
    if part == "tail": return 1.35
    if part == "jaw": return 2.3
    return 1.15 + .75 * cl((p.y + 1.15) / .15) + .6 * cl((1.66 - p.z) / .1) * cl((-1.2 - p.y) / .05)
B.SHAG = shag
def tuft(b, where, flow, look, gap): B.fur("head", b, flow, look, lambda p: gap, lambda p: not where(p))
def head(b, EYE, ch, NOSE):
    near = lambda p: min((p - EYE[s]).length for s in (-1, 1))
    # a beard and moustache that fall from the muzzle
    tuft(b, lambda p: p.y < -1.20 and 1.50 < p.z < 1.66 and (p - NOSE).length > .085, lambda p, n: (p.x * 2.2, .28, -1), lambda p, n: (.15 + .09 * cl((1.60 - p.z) / .1), .0085, .22, mix(B.PALE, B.CREAM, .18 + .5 * N3(p, 6, 2))), .0125)
    # a fringe from the top of the skull, parted over the nose, that stops above the eyes
    tuft(b, lambda p: p.z > 1.845 and p.y < -.86 and abs(p.x) < .25 and near(p) > .075, lambda p, n: (p.x * 2.6 + math.copysign(.35, p.x), -.45, -.10), lambda p, n: (.088 if abs(p.x) < .17 else .12, .0098, .24, mix(mix(B.GOLD, B.CREAM, .4 + .6 * N3(p, 7, 4)), B.PALE, cl(1 - abs(p.x) / .06) * .85)), .0155)
    # eyebrows, two small thick brushes
    tuft(b, lambda p: any(abs(p.x - s * .135) < .055 and .050 < p.z - EYE[s].z < .105 for s in (-1, 1)) and p.y < -1.0, lambda p, n: (p.x * 2.4, -.35, .45), lambda p, n: (.050, .0075, .34, mix(B.PALE, B.CREAM, .35)), .0095)
B.EXTRA = {"head": head}
if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); B.build(); B.puppy(); B.joints(); B.JOINT.pop("tag", None); B.OUT.pop("tag", None); d = ROOT / "library/props"; B.save(d / "af_dog")
    for i in range(3): (d / "af_dog" / f"preview_{i}.png").unlink(missing_ok=True)
