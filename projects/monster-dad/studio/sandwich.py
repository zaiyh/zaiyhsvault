"""Uncle Ray's sandwich, a big bite already gone. Helpers from suit.py. blender -b -P projects/monster-dad/studio/sandwich.py  -> out/monster-dad/look/sandwich.blend (object: sandwich; centre 0,0,0; bite faces +Y, his mouth; front -Y)"""
from pathlib import Path
HERE = Path(__file__).resolve().parent; src = (HERE / "suit.py").read_text(encoding="utf8"); __file__ = str(HERE / "suit.py")
exec(src[:src.index("# ---- torso: foam muscles")]); PARTS.clear(); PARTS["sandwich"] = []
def bite(f, z0, z1):
    for x, y, r in ((0, .5, .2), (-.2, .46, .15), (.2, .46, .15)): f.cap((x, y, z0), (x, y, z1), r, r, .015, cut=True, mirror=False)
def layer(f, budget, paint, amp=0, fr=6):
    v, q = f.mesh(); v = S.smooth(q, v, 1).astype(np.float32); n = S.normals(v, q); d = amp * S.fbm(v * fr, 1, 3, 4); o = mk("sandwich", v + n * d[:, None], q, paint(v, n, d), foam); m = o.modifiers.new("d", "DECIMATE"); m.ratio = min(1, budget / (2 * len(q)))
CRUST, CRUMB, TOAST = C(156, 92, 40), C(240, 212, 160), C(212, 154, 88)
def bread(zc):
    f = S.Field((-.9, -.65, zc - .25), (.9, .7, zc + .25), .012); box(f, (0, 0, zc), (.62, .4, .095), .07, .03); f.ell((.3, -.36, zc), (.34, .12, .095), .05); f.ell((0, 0, zc), (.6, .38, .115), .03); bite(f, zc - .3, zc + .3)
    def paint(v, n, d):
        e = np.maximum(np.abs(v[:, 0]) / .66, np.abs(v[:, 1]) / .45); side = np.clip(1.4 - np.abs(n[:, 2]) * 1.8, 0, 1); inb = np.min([np.hypot(v[:, 0] - x, v[:, 1] - y) - r for x, y, r in ((0, .5, .2), (-.2, .46, .15), (.2, .46, .15))], 0) < .03
        c = mix(np.tile(TOAST, (len(v), 1)), CRUMB, np.clip(S.fbm(v, 5, 3, 7) * 1.2 + .35, 0, 1) * .7); c = mix(c, CRUST, np.clip((e - .86) / .1, 0, 1) * .8 + side * .5); c = mix(c, CRUMB, inb * 1.0); return mix(c, c * .6, np.clip(-d / .012, 0, 1) * .6)
    layer(f, 3200, paint, .014, 5)
bread(-.23); bread(.25)
def sheet(z, rx, ry, wave, k, col, dark, th=.018, seed=0):                     # a frilly leaf, ham or cheese: a sheet whose edge ripples
    NA, NR = 72, 9; vs, cs, Q = [], [], []
    for side in (1, -1):
        b = len(vs)
        for i in range(NR):
            r = i / (NR - 1)
            for j in range(NA):
                a = 2 * math.pi * j / NA; sq = (abs(math.cos(a)) ** 5 + abs(math.sin(a)) ** 5) ** -.2; w = math.sin(a * k + seed) + .5 * math.sin(a * (k * 2 + 1) + seed * 2); x, y = rx * sq * math.cos(a) * r, ry * sq * math.sin(a) * r
                y = min(y, .3) if abs(x) < .34 else y; vs.append((x, y, z + side * th / 2 + wave * w * max(0, r - .7) / .3 - .03 * max(0, r - .8) / .2)); cs.append(col * (1 - .25 * (1 - r)) if w * r < .3 else col * .6 + dark * .4)
        F = [(b + i * NA + j, b + (i + 1) * NA + j, b + (i + 1) * NA + (j + 1) % NA, b + i * NA + (j + 1) % NA) for i in range(NR - 1) for j in range(NA)]; Q += F if side > 0 else [q[::-1] for q in F]
    b = NA * NR; o = (NR - 1) * NA; Q += [(o + j, b + o + j, b + o + (j + 1) % NA, o + (j + 1) % NA) for j in range(NA)]; mk("sandwich", vs, Q, np.array(cs), foam)
sheet(-.1, .72, .5, .045, 11, C(112, 176, 62), C(58, 116, 36), seed=1); sheet(-.055, .7, .49, .04, 9, C(140, 196, 80), C(70, 130, 44), seed=3)
sheet(.005, .67, .46, .022, 5, C(232, 138, 130), C(196, 88, 92), .03, 2); sheet(.045, .68, .47, .018, 4, C(238, 156, 146), C(200, 96, 100), .03, 5)
for x, y in ((-.36, -.2), (.02, -.26), (.38, -.18), (-.45, .14), (.45, .16)):
    f = S.Field((x - .35, y - .35, .02), (x + .35, y + .35, .2), .014); f.cap((x, y, .1), (x, y, .105), .03, .03, .01, mirror=False); X, Y, Zz = np.meshgrid(*f.ax, indexing="ij"); a = np.hypot(X - x, Y - y) - .2; b = np.abs(Zz - .1) - .02; f.d = (np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0) - .012).astype(np.float32)
    layer(f, 500, lambda v, n, d: mix(np.tile(C(204, 44, 34), (len(v), 1)), C(238, 120, 84), np.clip((.16 - np.hypot(v[:, 0] - x, v[:, 1] - y)) / .04, 0, 1) * (np.sin(6 * np.arctan2(v[:, 1] - y, v[:, 0] - x)) > 0)))
sheet(.145, .66, .47, .012, 4, C(252, 196, 56), C(228, 150, 30), .035, 0)
for s in (-1, 1): mk("sandwich", [(s * .1, -.45, .16), (s * .62, -.45, .16), (s * .4, -.5, -.02), (s * .1, -.47, .13), (s * .62, -.47, .13), (s * .4, -.53, -.03)], [t if s > 0 else t[::-1] for t in ((0, 1, 2), (5, 4, 3), (0, 3, 4), (0, 4, 1), (1, 4, 5), (1, 5, 2), (2, 5, 3), (2, 3, 0))], np.tile(C(250, 190, 50), (6, 1)), foam)
dg = bpy.context.evaluated_depsgraph_get(); L = PARTS["sandwich"]
for o in L:
    if o.modifiers: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); o.modifiers.clear(); o.data = me
with bpy.context.temp_override(active_object=L[0], selected_editable_objects=L): bpy.ops.object.join()
BITES = ((.24, -.5, .38), (-.08, -.6, .26), (.56, -.6, .26)); BC = np.array((.24, -1.1)); ca = next(iter(L[0].data.color_attributes)); assert ca.domain == "POINT", ca.domain      # a bite: every layer pushed back to the same scalloped wall
for v in L[0].data.vertices:
    p = np.array(v.co[:2]); d = p - BC; l = np.linalg.norm(d); d = d / l; far = l
    for x, y, r in BITES:
        m = np.array((x, y)) - BC; b = d @ m; h = r * r - (m @ m - b * b)
        if h > 0: far = max(far, b + h ** .5)
    if any(math.hypot(p[0] - x, p[1] - y) < r for x, y, r in BITES) or (far > l and l < 1.0):
        w = BC + d * (far - .004 * (v.index % 3)); v.co.x, v.co.y = w; z = v.co.z
        if z < -.12 or z > .17: ca.data[v.index].color = (.86, .68, .42, 1)
L[0].name = "sandwich"; assert np.isfinite([c for v in L[0].data.vertices for c in v.co]).all(); bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "sandwich.blend")); say("saved")
