"""Faces that point the wrong way are invisible in Studio (holes in windows, shutters, walls). Looks at every model from 14 sides and counts the
first faces hit that show their back. blender -b <file.blend> -P scripts/blender/props/inside_out.py -- [limit %, default 1]   exit 1 when a model is over the limit.
Run it on every new kit before to_studio.py. Cause in the city kit, 2027-01-01: recalc_face_normals on boxes made of loose faces guesses; see fclass_kit.obj(keep=True)."""
import bpy, sys, numpy as np
from mathutils import Vector; from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []; LIM = float(a[0]) if a else 1.; N = 44; bad = 0
D = [Vector(d).normalized() for d in [(0, 1, 0), (0, -1, 0), (1, 0, 0), (-1, 0, 0), (.02, .03, -1), (.02, .03, 1)] + [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-.6, .6)]]
for o in sorted(bpy.data.objects, key=lambda o: o.name):
    if o.type != "MESH" or not o.data.polygons: continue
    v = [x.co.copy() for x in o.data.vertices]; T = BVHTree.FromPolygons(v, [tuple(p.vertices) for p in o.data.polygons]); w = np.array(v); c = Vector((w.min(0) + w.max(0)) / 2); R = float(np.linalg.norm(w.max(0) - w.min(0))) / 2; hit = back = low = 0
    for d in D:
        u = d.orthogonal().normalized(); q = d.cross(u); W = w - np.array(c); pu, pq = W @ np.array(u), W @ np.array(q)
        for i in range(N):
            for j in range(N):
                r = T.ray_cast(c - d * (R + 1) + u * float(pu.min() + (i + .47) / N * np.ptp(pu)) + q * float(pq.min() + (j + .53) / N * np.ptp(pq)), d)
                if r[0] is None: continue
                b = r[1].dot(d) > 1e-4
                if d.z > .1: low += b                                          # seen from underneath: open bottoms are normal, only reported
                else: hit += 1; back += b
    s = 100 * back / max(hit, 1); bad += s > LIM; print(f"[sides] {'BAD' if s > LIM else 'ok '} {o.name} {s:.1f}% inside out of {hit}, {low} more from underneath", flush=True)
print("[sides]", "FAIL" if bad else "PASS", bad, "models over", LIM, "%"); sys.stdout.flush(); import os; os._exit(1 if bad else 0)
