"""Pie, second build (zaiyh 2026-12-29, "super undetailed" / "fix the pie. The piece of pie and the pie itself"). Same size, origin and wedge as pie_kit.py, so it drops into the same shots.
Built after the picture zaiyh sent: thin base, one solid glossy filling with fruit pressed into a flat cut side, narrow strips woven tight on the diagonal, a thin wavy edge standing up at the back.
No loose cherry balls, no sugar, no fat strips (he refused that version). Colour is painted per corner.
  blender -b -P scripts/blender/props/pie_kit2.py -- library/props [names]      -> library/props/<name>/<name>_vc.npz + preview_vc.png (sent to Studio by projects/pie/studio/push_vc.py)"""
import bpy, bmesh, math, random, sys
from pathlib import Path
import numpy as np
from mathutils import Vector, Matrix, noise
sys.path.insert(0, str(Path(__file__).parent))
RAD, WEDGE = 1.08, 46
T = lambda x, y, z: Matrix.Translation((x, y, z)); RZ = lambda d: Matrix.Rotation(math.radians(d), 4, "Z")
lerp = lambda a, b, u: a + (b - a) * min(1, max(0, u))
N3 = lambda p, s, k=0: noise.noise(Vector(p) * s + Vector((k * 7.1, k * 3.3, k * 5.7)))
P = {}                                          # mesh name -> list of (object, paint)

def ob(bm, name, paint, M=None, smooth=True):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if M is not None: me.transform(M)
    me.shade_smooth() if smooth else me.shade_flat(); P.setdefault(name, []).append((o, paint)); return o

def skin(rings, name, paint, closed=False):
    """rings of points, each a loop. closed = the last ring joins the first (a torus)"""
    bm = bmesh.new(); V = [[bm.verts.new(p) for p in r] for r in rings]; n = len(V[0])
    for a, b in zip(V, V[1:] + (V[:1] if closed else [])):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if not closed: bm.faces.new(V[0][::-1]); bm.faces.new(V[-1])
    return ob(bm, name, paint)

def jig(p, a, s, k=0): p = Vector(p); return p + Vector((N3(p, s, k), N3(p, s, k + 1), N3(p, s, k + 2))) * a

TOP = lambda r: .53 - .05 * r * r               # the filling's top, nearly flat
def lobes(p, s=8.5):
    """fruit pressed together: 1 in the middle of a piece, 0 in the crease between two"""
    q = Vector(p) * s + Vector((N3(p, 5, 1), N3(p, 5, 2), N3(p, 5, 3))) * .5; d = noise.voronoi(q)[0]; return min(1, (d[1] - d[0]) * 1.9)
def filling(p, n):
    u = lobes(p); q = N3(p, 26, 4); c = lerp(np.array((104, 4, 16)) / 255, np.array((200, 18, 34)) / 255, u + .35 * q); return lerp(c, np.array((226, 52, 58)) / 255, 1.5 * (u - .62) + .8 * q)
def pastry(p, n):
    q = N3(p, 5, 6) * .6 + N3(p, 15, 7) * .4 + N3(p, 38, 8) * .22; c = lerp(np.array((250, 216, 138)) / 255, np.array((236, 178, 84)) / 255, .5 + 1.1 * q); c = lerp(c, np.array((212, 142, 58)) / 255, 1.5 * (q - .12) + .25 * (1 - abs(n.z)))
    return lerp(c, np.array((190, 116, 46)) / 255, 2.2 * (p.z - .70) + .8 * q)

def ribbon(off, turn, sign, name):
    """one flat lattice strip, over one and under the next; the weave runs corner to corner of the slice"""
    L = math.sqrt(max(0, .925 ** 2 - off * off)); n = max(6, int(74 * L)); w, h, rings = .062, .021, []
    for i in range(n + 1):
        x = -L + 2 * L * i / n; z = TOP(math.hypot(x, off)) + .040 + .021 * sign * math.cos(math.pi * x / GAP); ring = []
        for u, v in ((-1, -.6), (-.6, -1), (.6, -1), (1, -.6), (1, .35), (.62, .95), (0, 1.12), (-.62, .95), (-1, .35)):
            q = (off + w * u * (1 + .07 * N3((x, off, sign), 4)), x, z + h * v); c, d = math.cos(turn), math.sin(turn); ring.append(jig((q[0] * c - q[1] * d, q[0] * d + q[1] * c, q[2]), .005, 14, 2))
        rings.append(ring)
    skin(rings, name, pastry)
GAP = .186
SOLVER = "MANIFOLD"

def shell():
    """thin base and side in one piece, its edge standing up in a loose wave"""
    pr = [(.01, 0), (.4, 0), (.78, 0), (.845, .025), (.89, .13), (.94, .27), (.985, .41), (1.02, .51), (1.07, .60), (1.12, .68), (1.155, .745), (1.16, .775), (1.135, .785), (1.10, .755), (1.06, .69), (1.01, .61), (.965, .53), (.93, .42), (.885, .28), (.835, .14), (.79, .062), (.74, .05), (.4, .05), (.01, .05)]
    seg, N, rings = 360, 28, []
    for r, z in pr:
        k = min(1, max(0, (z - .47) / .28)); ring = []
        for i in range(seg):
            a = i / seg * math.tau; f = N * a + .5 * math.sin(3 * a); q = r + .036 * k * math.cos(f); h = z + k * (.030 * math.cos(f + .5) + .016 * math.sin(5 * a)); ring.append(jig((q * math.cos(a), q * math.sin(a), h), .006 if r > .05 else 0, 9, 4))
        rings.append(ring)
    skin(rings, "shell", pastry)

def baked(edge):
    """golden brown with an egg wash: pale in the folds, toasted along edges and ridges, streaks along the strip"""
    def f(p, n):
        q = N3(p, 4, 6) * .6 + N3(p, 13, 7) * .45 + N3(p, 34, 8) * .25; c = lerp(np.array((244, 188, 100)) / 255, np.array((212, 122, 38)) / 255, .55 + 1.1 * q)
        c = lerp(c, np.array((150, 70, 18)) / 255, 1.25 * edge(p, n) + 1.3 * (q - .16)); return lerp(c, np.array((255, 226, 160)) / 255, 5 * (n.z - .93) * max(0, .25 + 1.5 * N3(p, 9, 12)))
    return f
def band(off, turn, sign, name):
    """whole pie: a wide flat strip, over one and under the next"""
    L = math.sqrt(max(0, 1.03 ** 2 - off * off)); n = int(66 * L); w, h, rings = .094, .028, []; c, d = math.cos(turn), math.sin(turn); U = ((-1, -.5), (-.7, -1), (0, -1), (.7, -1), (1, -.5), (1, .3), (.86, .85), (.5, 1.05), (0, 1.12), (-.5, 1.05), (-.86, .85), (-1, .3))
    for i in range(n + 1):
        x = -L + 2 * L * i / n; z = TOP(math.hypot(x, off)) + .062 + .032 * sign * math.cos(math.pi * x / BGAP); z -= .05 * max(0, abs(x) - L + .12) / .12
        rings.append([jig(((off + w * u * (1 + .09 * N3((x, off, sign), 3))) * c - x * d, (off + w * u) * d + x * c, z + h * v), .007, 11, 2) for u, v in U])
    skin(rings, name, baked(lambda p, n: max(0, (abs(p.x * c + p.y * d - off) / w - .72) * 2.2)))
BGAP = .37
def rope():
    """the edge: pinched and twisted all the way round"""
    seg, m, N, rings = 34 * 14, 20, 34, []
    for i in range(seg):
        a = i / seg * math.tau; ring = []
        for t in range(m): b = t / m * math.tau; g = .5 + .5 * math.cos(N * a - 1.5 * math.sin(b) - .9 * math.cos(b)); q = .070 + .040 * g ** .8; r = 1.085 + 1.18 * q * math.cos(b); ring.append(jig((r * math.cos(a), r * math.sin(a), .585 + q * math.sin(b)), .007, 8, 3))
        rings.append(ring)
    skin(rings, "rope", baked(lambda p, n: 9 * (math.hypot(math.hypot(p.x, p.y) - 1.085, p.z - .585) - .088) * (.6 + .4 * n.z)), True)
def cherry(M):
    I = M.inverted()
    def f(p, n): l = (I @ p).normalized(); c = lerp(np.array((186, 12, 26)) / 255, np.array((92, 2, 14)) / 255, .5 - .6 * n.z + .4 * N3(p, 8, 11)); return lerp(c, np.array((255, 132, 120)) / 255, 5 * (l.dot(Vector((-.4, -.35, .85)).normalized()) - .86))
    return f
def fruit():
    rnd = random.Random(5)
    for i in range(9):
        for j in range(9):
            x, y = (i - 4) * .205 + rnd.uniform(-.045, .045), (j - 4) * .205 + rnd.uniform(-.045, .045); r = math.hypot(x, y)
            if r > .92: continue
            q = rnd.uniform(.088, .112); M = T(x, y, TOP(r) + rnd.uniform(.0, .03)); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=q); ob(bm, "fruit", cherry(M), M)
def dish():
    """white fluted china, same origin as the pie"""
    seg, rings = 34 * 12, []; pr = [(.01, -.05), (.93, -.05), (.98, -.03), (1.06, .20), (1.13, .44), (1.17, .475), (1.18, .50), (1.16, .515), (1.11, .50), (1.03, .22), (.95, .0), (.90, -.02), (.01, -.02)]
    for r, z in pr:
        k = max(0, min(1, (r - .92) / .06)) * (1 if z < .46 else .55); rings.append([((r + .034 * k * abs(math.cos(17 * a)) ** .7 - .017 * k) * math.cos(a), (r + .034 * k * abs(math.cos(17 * a)) ** .7 - .017 * k) * math.sin(a), z) for a in [i / seg * math.tau for i in range(seg)]])
    skin(rings, "china", lambda p, n: lerp(np.array((250, 248, 243)) / 255, np.array((196, 196, 204)) / 255, 1.3 * (1 - abs(math.cos(17 * math.atan2(p.y, p.x))) ** .7) - .35 if math.hypot(p.x, p.y) > .97 and p.z < .46 else 0))

def whole(kind="slice"):
    if kind == "dish": return dish()
    if kind == "slice": shell()
    else: skin([[(r * math.cos(a), r * math.sin(a), z) for a in [i / 160 * math.tau for i in range(160)]] for r, z in ((.01, 0), (.80, 0), (.90, .06), (1.0, .30), (1.09, .54), (1.03, .56), (.94, .31), (.84, .09), (.76, .05), (.01, .05))], "shell", pastry); rope(); fruit()
    seg, rings = 200, []
    for r, z in [(.01, .045), (.74, .045), (.79, .056), (.87, .22), (.95, .45)] + [(q, None) for q in np.linspace(.965, .01, 34)]:
        rings.append([(r * math.cos(a), r * math.sin(a), z if z is not None else TOP(r) + (.03 * lobes((r * math.cos(a), r * math.sin(a), .5)) - .015) * (r > .05)) for a in [i / seg * math.tau for i in range(seg)]])
    skin(rings, "filling", filling)
    if kind != "slice":
        for i in range(-2, 3):
            for t, nm in ((math.radians(45), "stripA"), (math.radians(-45), "stripB")): band(i * BGAP, t, (1 if i % 2 else -1) * (-1 if nm == "stripB" else 1), nm)
        return
    for i in range(-5, 6):
        for t, nm in ((math.radians(45), "stripA"), (math.radians(-45), "stripB")): ribbon((i + .0) * GAP, t, (1 if i % 2 else -1) * (-1 if nm == "stripB" else 1), nm)

def cutter(deg, z0=-1, z1=2):
    bm = bmesh.new(); A = [math.radians(-90 + deg * t) for t in (-.5, -.25, 0, .25, .5)]; Q = [(0, 0)] + [(3 * math.cos(a), 3 * math.sin(a)) for a in A]
    lo, hi = [[bm.verts.new((x, y, z)) for x, y in Q] for z in (z0, z1)]; bm.faces.new(lo[::-1]); bm.faces.new(hi)
    for i in range(len(Q)): j = (i + 1) % len(Q); bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("cut"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("cut", me); bpy.context.scene.collection.objects.link(o); return o
def tooth(x, y, r, z0=-.2, z1=1.2):               # many rings, so the bitten filling can carry paint
    seg = 34; bm = bmesh.new(); V = [[bm.verts.new((x + r * math.cos(a), y + r * math.sin(a), z0 + (z1 - z0) * h / 44)) for a in [i / seg * math.tau for i in range(seg)]] for h in range(45)]
    for A, B in zip(V, V[1:]):
        for i in range(seg): bm.faces.new((A[i], A[(i + 1) % seg], B[(i + 1) % seg], B[i]))
    bm.faces.new(V[0][::-1]); bm.faces.new(V[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("cut"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("cut", me); bpy.context.scene.collection.objects.link(o); return o

def cut(C, op):
    bpy.context.view_layer.update()
    for name, L in P.items():
        keep = []
        for o, f in L:
            for c in C: m = o.modifiers.new("c", "BOOLEAN"); m.operation = op; m.solver = SOLVER; m.object = c
            dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); o.modifiers.clear(); o.data = me
            if len(me.polygons): me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(40)); keep.append((o, f))
            else: bpy.data.objects.remove(o)
        P[name] = keep
    for c in C: bpy.data.objects.remove(c)

def face(deg, side):
    """the cut side of the filling: one flat wall of pressed fruit, finely modelled so the paint is sharp"""
    for s in (-1, 1):
        a = math.radians(-90 + s * deg / 2); d = Vector((math.cos(a), math.sin(a), 0)); n = Vector((-d.y, d.x, 0)) * s * side; nx, nz = 72, 32; bm = bmesh.new(); F, B = [], []
        for i in range(nx + 1):
            f, b = [], []
            for j in range(nz + 1):
                v = j / nz; z = .052 + (.505 - .052) * v; R = min(.79 + (z - .056) * .40, .955); r = .015 + (R - .015) * i / nx; z = .052 + (TOP(r) + .004 - .052) * v; q = d * r + Vector((0, 0, z)); e = min(1, 8 * min(v, 1 - v, i / nx + .1, 1 - i / nx))
                f.append(bm.verts.new(q + n * (.002 + .020 * lobes(q) * e))); b.append(bm.verts.new(q - n * .03))
            F.append(f); B.append(b)
        for G, o in ((F, 1), (B, -1)):
            for i in range(nx):
                for j in range(nz): bm.faces.new((G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1])[::o])
        for i in range(nx): bm.faces.new((F[i][0], B[i][0], B[i + 1][0], F[i + 1][0])); bm.faces.new((F[i][nz], F[i + 1][nz], B[i + 1][nz], B[i][nz]))
        for j in range(nz): bm.faces.new((F[0][j], F[0][j + 1], B[0][j + 1], B[0][j])); bm.faces.new((F[nx][j], B[nx][j], B[nx][j + 1], F[nx][j + 1]))
        ob(bm, "wall" + ("L" if s < 0 else "R"), filling)

def make(name):
    bpy.ops.wm.read_factory_settings(use_empty=True); P.clear(); whole("dish" if name == "pie_dish" else "slice" if "slice" in name else "pie")
    if name == "pie_cut": cut([cutter(WEDGE)], "DIFFERENCE"); face(WEDGE, -1)
    if name.startswith("pie_slice"): cut([cutter(WEDGE - 3)], "INTERSECT"); face(WEDGE - 3, 1)
    if name == "pie_slice_bit": [cut([tooth(*q)], "DIFFERENCE") for q in ((0, -.15, .33), (-.172, -.36, .17, -.21, 1.21), (.168, -.355, .172, -.22, 1.22), (.004, -.42, .19, -.23, 1.23))]

def save(name, out):
    D = {}; out.mkdir(parents=True, exist_ok=True); tot = 0; sc = bpy.context.scene
    for m, L in P.items():
        V, N, C, F, o0 = [], [], [], [], 0
        for o, f in L:
            me = o.data; me.calc_loop_triangles(); cn = me.corner_normals; vp = [v.co.copy() for v in me.vertices]; key = {}; A = me.color_attributes.new("Col", "FLOAT_COLOR", "CORNER")
            for t in me.loop_triangles:
                idx = []
                for li in t.loops:
                    vi = me.loops[li].vertex_index; nn = cn[li].vector; q = (vi, round(nn.x, 2), round(nn.y, 2), round(nn.z, 2))
                    if q not in key: key[q] = o0 + len(key); c = np.clip(f(vp[vi], nn), 0, 1); V.append(vp[vi][:]); N.append(nn[:]); C.append(c)
                    idx.append(key[q]); A.data[li].color = (*(np.array(C[key[q]]) ** 2.2), 1)
                F.append(idx)
            o0 += len(key); mt = bpy.data.materials.new("v"); mt.use_nodes = True; b = mt.node_tree.nodes["Principled BSDF"]; at = mt.node_tree.nodes.new("ShaderNodeAttribute"); at.attribute_name = "Col"; mt.node_tree.links.new(at.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .25 if m in ("filling", "fruit", "china", "wallL", "wallR") else .6; me.materials.clear(); me.materials.append(mt)
        if not F: continue
        assert len(F) <= 20000 and len(V) < 60000, (name, m, len(F), len(V)); tot += len(F); Vn = np.array(V, "f4"); Nn = np.array(N, "f4"); y = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1)       # Blender front -Y -> Studio +Z
        D[m + "_v"], D[m + "_n"], D[m + "_c"], D[m + "_f"] = y(Vn), y(Nn), (np.array(C) * 255).round().astype("u1"), np.array(F, "u2")
    np.savez_compressed(out / f"{name}_vc.npz", **D); view = ((1.5, -2.6, 2.1), (0, -.15, .25)) if not name.startswith("pie_slice") else ((-1.75, -2.0, 1.75), (.0, -.60, .33))
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.location = view[0]; cam.rotation_euler = (Vector(view[1]) - cam.location).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = 46 if not name.startswith("pie_slice") else 60
    for e, r, s in ((3.2, (50, 0, 35), "SUN"), (1.0, (60, 0, -70), "SUN")): l = bpy.data.objects.new("s", bpy.data.lights.new("s", s)); l.data.energy = e; l.rotation_euler = [math.radians(q) for q in r]; sc.collection.objects.link(l)
    sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (.35, .31, .27, 1); sc.view_settings.view_transform = "Standard"
    sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = sc.render.resolution_y = 640; sc.render.filepath = str(out / "preview_vc.png"); bpy.ops.render.render(write_still=True); print("[pie2]", name, tot, "tris", {m: len(D[m + "_f"]) for m in P if m + "_f" in D}, flush=True)

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]; root = Path(a[0]).resolve()
    for n in a[1:] or ("pie_whole", "pie_cut", "pie_slice", "pie_slice_bit", "pie_dish"): make(n); save(n, root / n)
