"""Baron, the dog in F Class: biscuit_fur's bones and joints, a small scruffy cream dog with brown patches, one ear up, a bit of rope for a collar (look.md, Cast).
  blender -b -P scripts/blender/props/baron.py                    -> library/props/baron/baron_vc.npz + joints.json + previews   (same part names and joints as biscuit_fur)
  blender -b -P scripts/blender/props/baron.py -- pack <0|1|2>    -> library/props/pack_dog_<n>: the same dog in few thick locks (about a fifth of the triangles) and another coat, for a crowd of dogs"""
import sys, math, bpy, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import biscuit_fur as B; from biscuit_fur import C, V, N3
from mathutils.bvhtree import BVHTree
ROOT = Path(__file__).resolve().parents[3]; A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []; PACK = int(A[1]) if A[:1] == ["pack"] else None
COAT = [(C(240, 224, 196), C(226, 200, 164), C(214, 184, 146), C(252, 244, 228), C(122, 80, 52)), (C(206, 202, 196), C(170, 166, 162), C(150, 146, 144), C(240, 238, 232), C(70, 66, 68)), (C(176, 118, 70), C(150, 96, 56), C(126, 78, 46), C(232, 206, 170), C(92, 58, 38))][PACK or 0]
B.NAME, B.COLLAR = "baron" if PACK is None else f"pack_dog_{PACK}", None; B.CREAM, B.GOLD, B.RUST, B.PALE, BROWN = COAT; cl = lambda x: min(1, max(0, x))
def shag(part, p, n):
    if part == "body": return 1.22 + .45 * cl((1.0 - p.z) / .25) + .5 * cl((p.z - 1.3) / .1) * cl((.2 - abs(p.x)) / .1)
    if part.startswith("leg"): return 1.25
    if part == "tail": return 1.3
    if part == "jaw": return 1.9
    if part == "head": return 1.1 + .9 * cl((p.z - 1.86) / .05) + .7 * cl((1.62 - p.z) / .1)
    return 1.05
B.SHAG = shag
if PACK is not None:
    f0 = B.fur
    def few(part, b, flow, look, gap, bald=lambda p: False):
        def lk(p, n): a, w, l, c = look(p, n); return a * 1.15, w * 2.3, l, c
        f0(part, b, flow, lk, lambda p: gap(p) * 2.35, bald)
    B.fur = few
def rope(b):
    t = BVHTree.FromBMesh(b); c, ax = V((0, -.775, 1.30)), V((0, -.60, .80)).normalized(); u = V((1, 0, 0)); w = ax.cross(u); R = []
    for i in range(64):
        a = i / 64 * math.tau; d = u * math.cos(a) + w * math.sin(a); h = t.ray_cast(c + d * 1.2, -d); R.append((h[0] - c).length if h[0] else .32)
    R = [sum(R[(i + k) % 64] for k in range(-4, 5)) / 9 + .085 for i in range(64)]; H = C(196, 160, 104)
    for s in range(3): B.tube("body", [c + (u * math.cos(a) + w * math.sin(a)) * (R[i % 64] + .024 * math.cos(a * 15 + s * math.tau / 3)) + ax * .024 * math.sin(a * 15 + s * math.tau / 3) for i in range(0, 192) for a in [i / 192 * math.tau]], .023, H * (.86 + .1 * s), True, 6)
    f = c + w * -(R[48]) if (w * -1).y < 0 else c + w * R[16]; B.ball("body", f + V((0, -.03, 0)), .062, H * .95, (1.1, .8, .9)); [B.tube("body", [f + V((s * .03, -.04, -.03)), f + V((s * .07, -.07, -.13)), f + V((s * .11, -.05, -.25))], lambda q: .022 + .012 * q, H * .9, seg=7) for s in (-1, 1)]
if PACK is None: B.EXTRA = {"body": rope}
def patch(part, v):                                                      # where he is brown: round one eye, one ear, a saddle, the tail's root, one foot
    n = np.array([N3(p, 5, 6) for p in v]) * .10; g = lambda *q: np.linalg.norm((v - np.array(q[:3])) / np.array(q[3:]), axis=1) + n
    d = {"head": lambda: g(.17, -1.02, 1.80, .19, .26, .20), "earR": lambda: np.zeros(len(v)), "earL": lambda: np.full(len(v), 1.02) + n * 3, "body": lambda: np.minimum(g(-.12, .22, 1.34, .42, .40, .42), g(.38, -.34, 1.02, .2, .2, .2)), "tail": lambda: g(0, .95, 1.16, .2, .28, .25), "legBL": lambda: g(-.25, .60, .80, .25, .3, .3)}.get(part)
    return np.clip((1.06 - d()) / .12, 0, 1)[:, None] if d else 0
if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); B.build(); H = C(196, 160, 104)
    for q, L in B.OUT.items(): B.OUT[q] = [(v, n, np.where((np.abs(c.max(1) - c.min(1) - .30) < 0)[:, None], c, c * (1 - patch(q, v)) + BROWN * (c.mean(1, keepdims=True) / .86) * patch(q, v)) if c.mean() > .32 and len(v) > 300 else c, f) for v, n, c, f in L]
    j = np.array(B.JOINT["earR"]); t = math.radians(-128); M = np.array([[math.cos(t), 0, math.sin(t)], [0, 1, 0], [-math.sin(t), 0, math.cos(t)]])   # the ear that stands up, its tip falls over
    def up(v, n): d = (v - j) @ M.T; k = np.clip((d[:, 2] - .24) / .25, 0, 1); d = d.copy(); d[:, 1] -= .16 * k ** 1.5; d[:, 2] -= .12 * k ** 1.5; d[:, 0] *= .8; return (d + j - (.05, 0, .03)).astype("f4"), (n @ M.T).astype("f4")
    B.OUT["earR"] = [(*up(v, n), c, f) for v, n, c, f in B.OUT["earR"]]
    B.puppy(); B.joints(); B.JOINT.pop("tag", None); B.OUT.pop("tag", None); B.save(ROOT / "library/props" / B.NAME)
