"""Shared helpers for F Class props (2027-01-01): rounded boxes in a distance field, wood grain and old silver as vertex colours, one .blend per prop, a quick look render.
Front faces -Y, floor at z 0."""
import sys, bpy, math, numpy as np; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import sculpt as S
lin = lambda *c: ((np.array(c, float) / 255 + .055) / 1.055) ** 2.4
def rbox(f, c, h, r=.06, k=.02):
    g = np.meshgrid(*f.ax, indexing="ij"); a = [np.abs(x - q) - (b - r) for x, q, b in zip(g, c, h)]
    f._put((slice(None),) * 3, (np.sqrt(sum(np.maximum(x, 0) ** 2 for x in a)) + np.minimum(np.maximum.reduce(a), 0) - r).astype("f4"), k, False)
def wood(v, n, ax, base, seed, worn=.0):
    """grain that runs along axis ax: fine lines, slow bands, a few dark streaks; paler where hands wore the edges"""
    p = v + np.array([seed * 3.7, seed * 1.3, seed * 2.1]); s = np.full(3, 11.); s[ax] = .55; q = p * s; w = p.copy(); w[:, ax] *= .35
    band = np.sin((w[:, (ax + 1) % 3] * 9 + w[:, (ax + 2) % 3] * 5 + 2.2 * S.noise(w, 1.3, seed)) * 2.2); line = S.noise(q, 1.6, seed + 1); streak = np.clip(S.noise(q * .6, 1, seed + 2) - .35, 0, 1)
    g = 1 + .17 * band + .24 * line - .8 * streak + .05 * S.noise(v, 3, seed + 3); return np.clip(base * g[:, None] * (1 + worn[:, None] * .55 if np.ndim(worn) else 1), 0, 1)
def crease(v, q, r=6):                                                         # + on edges that stick out, - in grooves, about -1..1
    n = S.normals(v, q); d = ((v - S.smooth(q, v.astype("f8"), r)) * n).sum(1); return np.clip(d / (np.percentile(np.abs(d), 97) + 1e-9), -1, 1)
class Prop:
    def __init__(s): bpy.ops.wm.read_factory_settings(use_empty=True)
    def add(s, name, parts, mat="paint"):
        V, Q, C, o = [], [], [], 0
        for v, q, c in parts: V.append(v); Q.append(np.asarray(q) + o); C.append(np.broadcast_to(c, (len(v), 3))); o += len(v)
        v, c = np.vstack(V), np.clip(np.vstack(C), 0, 1); me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], np.vstack(Q).tolist()); me.materials.append(bpy.data.materials.new(mat))
        at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype("f4").ravel()); me.shade_smooth()
        ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); print("[prop]", name, len(v), "verts", v.min(0).round(2), v.max(0).round(2)); return ob
    def save(s, out): bpy.ops.wm.save_as_mainfile(filepath=str(Path(out).resolve()))
def stroke(ch, x, z, h, y):
    """letter as polylines cut by a knife: list of 3D point lists. x = left edge seen from the front (-Y), which is -x side"""
    w = h * .62; A = lambda *p: [(x + a * w, y, z + b * h) for a, b in p]; arc = lambda cx, cz, rx, rz, a0, a1, n=12: [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + rz * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    return [A(*l) for l in {"T": [[(0, 1), (1, .97)], [(.5, .98), (.47, 0)]], "O": [arc(.5, .5, .5, .5, 90, 450, 20)], "B": [[(.05, 0), (.05, 1)], [(.05, 1)] + arc(.45, .76, .42, .24, 90, -90, 8) + [(.05, .52)], [(.05, .52)] + arc(.5, .26, .48, .26, 90, -90, 8) + [(.05, 0)]],
        "Y": [[(0, 1), (.5, .5)], [(1, 1.02), (.5, .5), (.46, 0)]], "F": [[(.1, 0), (.1, 1), (.9, 1)], [(.1, .52), (.7, .52)]], "E": [[(.9, 0), (.1, 0), (.1, 1), (.9, 1)], [(.1, .5), (.75, .5)]], "D": [[(.05, 0), (.05, 1)] + arc(.4, .5, .55, .5, 90, -90, 12) + [(.05, 0)]],
        "C": [arc(.55, .5, .5, .5, 50, 310, 16)], "A": [[(0, 0), (.5, 1), (1, 0)], [(.2, .38), (.8, .38)]], "S": [arc(.5, .74, .42, .26, 30, 270, 12) + arc(.5, .25, .44, .26, 90, -150, 12)]}[ch]]
def look(out, target, dist, yaw=0, pitch=8, lens=60, size=(900, 1200), sun=3.0, back=(.055, .06, .075), glow=()):
    sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.render.resolution_x, sc.render.resolution_y = size; sc.view_settings.view_transform = "Standard"
    for m in bpy.data.materials:
        m.use_nodes = True; t = m.node_tree; b = t.nodes["Principled BSDF"]; a = t.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Col"; t.links.new(a.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .32 if "silver" in m.name else .6; b.inputs["Metallic"].default_value = .55 if "silver" in m.name else 0
        if m.name.startswith("glow"): t.links.new(a.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 5
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (*back, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.6
    def area(loc, e, s, col): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = s; l.color = col; o = bpy.data.objects.new("l", l); o.location = loc; sc.collection.objects.link(o); d = np.array(target) - np.array(loc); import mathutils; o.rotation_euler = mathutils.Vector(d).to_track_quat("-Z", "Y").to_euler()
    D = dist; T = np.array(target, float); area(T + (-.7 * D, -.5 * D, .55 * D), 16 * sun * D * D, .35 * D, (1, .9, .74)); area(T + (.9 * D, -.35 * D, .2 * D), 5 * sun * D * D, .5 * D, (.6, .72, 1)); area(T + (.2 * D, .8 * D, .7 * D), 9 * sun * D * D, .3 * D, (.9, .9, 1))
    bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); g = bpy.context.object; gm = bpy.data.materials.new("floor"); gm.use_nodes = True; gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.06, .055, .05, 1); g.data.materials.append(gm)
    import mathutils; cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); y, p = math.radians(yaw), math.radians(pitch); cam.location = T + D * np.array([math.sin(y) * math.cos(p), -math.cos(y) * math.cos(p), math.sin(p)]); cam.rotation_euler = (mathutils.Vector(T) - cam.location).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens; sc.camera = cam
    sc.render.filepath = str(Path(out).resolve()); sc.render.image_settings.file_format = "JPEG"; bpy.ops.render.render(write_still=True)
# direct meshes for turned, bent and boxed things: light, and quick to build
import bmesh
IRON, COPPER, BRASS, STEEL = lin(58, 56, 58), lin(176, 98, 58), lin(188, 148, 74), lin(160, 164, 168); OAK, PALE, DARK, CREAM = lin(166, 110, 62), lin(214, 164, 106), lin(112, 70, 40), lin(232, 222, 198)
def skin(rings, closed=True, caps=True):                                       # rings of equal length -> one skin
    n = len(rings[0]); v = [p for r in rings for p in r]; q = []
    for i in range(len(rings) - 1):
        for j in range(n if closed else n - 1): k = (j + 1) % n; q.append((i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j))
    if caps:
        for b in (0, (len(rings) - 1) * n): c = len(v); v.append(np.mean(v[b:b + n], 0)); q += [(b + j, b + (j + 1) % n, c, c) for j in range(n)]
    return np.array(v, float), q
def shell(v, nu, d):                                                            # a grid of points (rows of nu) as a thin closed sheet: open curved sheets get turned round at random by obj()
    v = np.asarray(v, float); n = len(v); R_ = n // nu; q = []
    for j in range(R_ - 1):
        for i in range(nu - 1): a = j * nu + i; q += [(a, a + 1, a + nu + 1, a + nu), (n + a + nu, n + a + nu + 1, n + a + 1, n + a)]
    e = list(range(nu)) + [j * nu + nu - 1 for j in range(1, R_)] + [(R_ - 1) * nu + i for i in range(nu - 2, -1, -1)] + [j * nu for j in range(R_ - 2, 0, -1)]
    return np.r_[v, v + np.array(d, float)], q + [(b, a, a + n, b + n) for a, b in zip(e, e[1:] + e[:1])]
def lathe(pr, n=32, at=(0, 0, 0)): T = np.linspace(0, 2 * np.pi, n, endpoint=False); v, q = skin([[(r * math.cos(t), r * math.sin(t), z) for t in T] for r, z in pr]); return v + at, q
def tube(pts, r, n=10):
    p = np.array(pts, float); r = np.broadcast_to(r, len(p)); d = np.gradient(p, axis=0); d /= np.linalg.norm(d, axis=1)[:, None] + 1e-9; u = np.cross(d[0], (.31, .9, .2)); R = []
    for i in range(len(p)): u = u - d[i] * (u @ d[i]); u /= np.linalg.norm(u); w = np.cross(d[i], u); R.append([p[i] + r[i] * (math.cos(t) * u + math.sin(t) * w) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)])
    return skin(R)
def block(c, h, b=.03):                                                        # box with bevelled edges
    c, h = np.array(c, float), np.array(h, float); o = lambda x, y: [(x, -y + b), (x, y - b), (x - b, y), (-x + b, y), (-x, y - b), (-x, -y + b), (-x + b, -y), (x - b, -y)]
    return skin([[(*(np.array(p) * s), z) for p in o(h[0], h[1])] for z, s in ((-h[2], 1 - b / max(h[0], h[1])), (-h[2] + b, 1), (h[2] - b, 1), (h[2], 1 - b / max(h[0], h[1])))])[0] + c, skin([[(0, 0, 0)] * 8] * 4)[1]
def turn(v, ax, deg, at=(0, 0, 0)): a = math.radians(deg); i, j = [(1, 2), (2, 0), (0, 1)][ax]; v = v.copy(); x, y = v[:, i].copy(), v[:, j].copy(); v[:, i] = x * math.cos(a) - y * math.sin(a); v[:, j] = x * math.sin(a) + y * math.cos(a); return v + at
arc = lambda c, r, a0, a1, n=14, pl="xz": [(c[0] + r * math.cos(math.radians(a)), c[1], c[2] + r * math.sin(math.radians(a))) if pl == "xz" else (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)), c[2]) for a in np.linspace(a0, a1, n)]
metal = lambda v, c, s=0, k=.1: c * (1 + k * S.noise(v, 5, s) + k * .7 * S.noise(v, 17, s + 1))[:, None]
def outward(me, N=40):                                                          # a loose piece that is seen mostly from behind is turned round (Studio hides backs). Not for caves: those are seen from inside
    from mathutils import Vector; from mathutils.bvhtree import BVHTree
    w = np.array([x.co for x in me.vertices]); F = [tuple(p.vertices) for p in me.polygons]; par = list(range(len(w)))
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for e in me.edges: par[f(e.vertices[0])] = f(e.vertices[1])
    T = BVHTree.FromPolygons(w.tolist(), F); c = w.min(0) / 2 + w.max(0) / 2; R = float(np.linalg.norm(np.ptp(w, 0))) / 2 + 1; C = {}
    for d in [(0, 1, .01), (0, -1, .01), (1, 0, .01), (-1, 0, .01), (.02, .03, -1)] + [(x, y, -.6) for x in (-1, 1) for y in (-1, 1)]:
        d = Vector(d).normalized(); u = d.orthogonal().normalized(); q = d.cross(u); pu, pq = (w - c) @ np.array(u), (w - c) @ np.array(q)
        for i in range(N):
            for j in range(N):
                r = T.ray_cast(Vector(c) - d * R + u * float(pu.min() + (i + .5) / N * np.ptp(pu)) + q * float(pq.min() + (j + .5) / N * np.ptp(pq)), d)
                if r[0] is not None: C.setdefault(f(F[r[2]][0]), [0, 0])[int(r[1].dot(d) > 0)] += 1
    bad = {k for k, (a, b) in C.items() if b > 2 * a + 3}
    for p in me.polygons:
        if f(p.vertices[0]) in bad: p.flip()
    me.update(); return len(bad)
def obj(name, parts, mat="paint", keep=False, out=False):                                 # keep: flat sheets and loose faces stay as wound (the guess below turns them round at random)
    V, F, Cc, k = [], [], [], 0
    for v, q, c in parts: V.append(v); F += [tuple(int(i) + k for i in (f[:3] if f[2] == f[3] else f)) for f in q]; Cc.append(np.broadcast_to(c, (len(v), 3))); k += len(v)
    v, c = np.vstack(V), np.clip(np.vstack(Cc), 0, 1); me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], F); me.materials.append(bpy.data.materials.get(mat) or bpy.data.materials.new(mat)); bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); todo = bm.faces
    if keep:
        bm.normal_update(); seen = set(); todo = []
        for f in bm.faces:
            if f.index in seen: continue
            I, st = [], [f]; seen.add(f.index)
            while st:
                g = st.pop(); I.append(g)
                for e in g.edges:
                    for h in e.link_faces:
                        if h.index not in seen: seen.add(h.index); st.append(h)
            if any(abs(g.normal.dot(f.normal)) < .999 for g in I): todo += I
    bmesh.ops.recalc_face_normals(bm, faces=list(todo)); bm.to_mesh(me); bm.free(); out and print("[turned round]", name, outward(me))
    at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype("f4").ravel()); me.shade_smooth(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); print("[prop]", name, len(v), "verts", v.min(0).round(2), v.max(0).round(2)); return o
