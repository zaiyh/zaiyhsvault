"""Pie (2026-12-29): the pie of "Never Eat A Pie With No Name". One solid pie is built, then really cut, so the slice fits the gap and shows its layers.
Centre at the origin, bottom at z = 0, the missing wedge faces -Y. Red is guilt: use pired nowhere but in filling. Studs."""
import bpy, bmesh, math, random
from mathutils import Vector
import kit
from kit import T, R
for n, c in {"picrust": (226, 164, 88), "pibrown": (190, 116, 52), "pidough": (244, 214, 158), "pired": (206, 22, 34), "picherry": (150, 8, 24), "pisugar": (255, 246, 226), "pitin": (150, 206, 190), "pitin2": (236, 240, 228)}.items():
    kit.ROBLOX[n] = ("SmoothPlastic", c); kit.MAT_DEFS[n] = kit._flat((.3, .3, .3), (.35, .35, .35), 4)
RAD, WEDGE = 1.08, 46
dome = lambda r: .64 - .15 * r * r

def solid(k, rings, mat, segs):
    """Closed skin over rings of points (each ring has segs points; first and last rings may be one point)."""
    bm = bmesh.new(); V = [[bm.verts.new(p) for p in ring] for ring in rings]
    for a, b in zip(V, V[1:]):
        for i in range(segs):
            j = (i + 1) % segs
            bm.faces.new((a[0], b[j], b[i]) if len(a) == 1 else (a[i], a[j], b[0]) if len(b) == 1 else (a[i], a[j], b[j], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return k.finish(k._obj("solid", bm), mat, T(0, 0, 0), 0, 0)

def turn(k, prof, mat, segs=72, wave=lambda a, r, z: (r, z)):
    ring = lambda r, z: [(0, 0, z)] if r == 0 else [(q * math.cos(a), q * math.sin(a), h) for a in [i / segs * math.tau for i in range(segs)] for q, h in [wave(a, r, z)]]
    return solid(k, [ring(r, z) for r, z in prof], mat, segs)

def strip(k, off, across, sign):
    """One lattice strip, going over and under the ones that cross it."""
    L = math.sqrt(max(0, 1.0 - off * off)); w, h, n = .115, .035, 44; rings = []
    for i in range(n + 1):
        s = -L + 2 * L * i / n; z = dome(math.hypot(s, off)) + .035 + .032 * sign * math.cos(math.pi * s / .37)
        if abs(s) > L - .12: z -= .05 * (abs(s) - L + .12) / .12
        P = [(off + w * math.cos(t) * (1 if abs(math.cos(t)) < .9 else .97), s, z + h * math.copysign(abs(math.sin(t)) ** .6, math.sin(t))) for t in [j / 10 * math.tau for j in range(10)]]
        rings.append([(y, x, q) if across else (x, y, q) for x, y, q in P])
    solid(k, [[tuple(sum(p[a] for p in rings[0]) / 10 for a in range(3))]] + rings + [[tuple(sum(p[a] for p in rings[-1]) / 10 for a in range(3))]], "picrust", 10)

def whole(k):
    rnd = random.Random(3)
    turn(k, [(0, 0), (.80, 0), (1.05, .50), (.97, .50), (.75, .08), (0, .08)], "pidough")
    turn(k, [(0, .07), (.74, .07), (.985, .47), (.9, dome(.9)), (.7, dome(.7)), (.45, dome(.45)), (.2, dome(.2)), (0, dome(0))], "pired")
    for i in range(6):
        for j in range(6):
            x, y = (i - 2.5) * .37 + rnd.uniform(-.03, .03), (j - 2.5) * .37 + rnd.uniform(-.03, .03)
            if math.hypot(x, y) < .86: k.ball(.105 + rnd.uniform(-.015, .015), "picherry" if rnd.random() < .6 else "pired", T(x, y, dome(math.hypot(x, y)) + .012), sub=3, squash=(1, 1, .7))
    for i in range(5):
        for across in (False, True): strip(k, (i - 2) * .37, across, (1 if i % 2 else -1) * (-1 if across else 1))
    N = 26; seg = N * 8; rings = []                                             # crimped rim: thumb pinches all the way round
    for t in [j / 14 * math.tau for j in range(14)]:
        ring = []
        for a in [i / seg * math.tau for i in range(seg)]:
            p = .5 + .5 * math.cos(a * N); r = RAD + .03 * p + (.125 + .03 * p) * math.cos(t); ring.append((r * math.cos(a), r * math.sin(a), .53 + .03 * p + (.075 + .035 * p) * math.sin(t)))
        rings.append(ring)
    bm = bmesh.new(); V = [[bm.verts.new(p) for p in r] for r in rings]
    for a in range(14):
        for i in range(seg): bm.faces.new((V[a][i], V[a][(i + 1) % seg], V[(a + 1) % 14][(i + 1) % seg], V[(a + 1) % 14][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k.finish(k._obj("rim", bm), "picrust", T(0, 0, 0), 0, 0)
    for i in range(N): a = (i + .0) / N * math.tau; k.ball(.055, "pibrown", T((RAD + .05) * math.cos(a), (RAD + .05) * math.sin(a), .662) @ R("Z", math.degrees(a)), sub=2, squash=(1.7, .8, .45))
    for i in range(60):
        a, r = rnd.random() * math.tau, rnd.uniform(.98, 1.2); k.box((.028,) * 3, "pisugar", T(r * math.cos(a), r * math.sin(a), .655 - 1.4 * (r - 1.09) ** 2) @ R("Z", rnd.random() * 90), bevel=0)

def cut(k, cutters, op):
    """Real cut through every piece. op DIFFERENCE keeps what is outside, INTERSECT what is inside."""
    keep = []
    for ob in k.pieces:
        mat = ob.data.materials[0]
        for c in cutters: m = ob.modifiers.new("cut", "BOOLEAN"); m.operation = op; m.solver = "EXACT"; m.object = c
        dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), depsgraph=dg); ob.modifiers.clear(); ob.data = me
        me.materials.clear(); me.materials.append(mat); me.polygons.foreach_set("material_index", [0] * len(me.polygons)); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(38))
        if len(me.polygons): keep.append(ob)
        else: bpy.data.objects.remove(ob)
    k.pieces = keep
    for c in cutters: bpy.data.objects.remove(c)

def wedge(k, deg):
    bm = bmesh.new(); A = [math.radians(-90 + deg * t) for t in (-.5, -.25, 0, .25, .5)]; P = [(0, 0)] + [(3 * math.cos(a), 3 * math.sin(a)) for a in A]
    lo, hi = [[bm.verts.new((x, y, z)) for x, y in P] for z in (-1, 2)]; bm.faces.new(lo[::-1]); bm.faces.new(hi)
    for i in range(len(P)): j = (i + 1) % len(P); bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return k._obj("wedge", bm)

def ooze(k, deg, side):
    """Filling that runs out of the cut faces."""
    rnd = random.Random(8)
    for s in (-1, 1):
        a = math.radians(-90 + s * deg / 2); d = Vector((math.cos(a), math.sin(a))); n = Vector((-d.y, d.x)) * s * side
        for r in (.34, .52, .70, .84): x = d * (r + rnd.uniform(-.04, .04)) + n * .012; k.ball(rnd.uniform(.06, .085), "picherry" if rnd.random() < .5 else "pired", T(x.x, x.y, rnd.uniform(.2, .42)), sub=3, squash=(1, 1, 1.15))

def pie_cut(k): whole(k); cut(k, [wedge(k, WEDGE)], "DIFFERENCE"); ooze(k, WEDGE, -1); [k.ball(.14, "pired", T(x, y, .09), sub=3, squash=(1.3, 1, .22)) for x, y in ((.0, -.42), (.1, -.62), (-.08, -.75))]
def pie_slice(k): whole(k); cut(k, [wedge(k, WEDGE - 3)], "INTERSECT"); ooze(k, WEDGE - 3, 1)
def pie_slice_bit(k):
    pie_slice(k); C = []
    for x, y, r in ((-.17, -.36, .17), (.0, -.42, .19), (.17, -.36, .17), (0, -.15, .33)):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=28, radius1=r, radius2=r, depth=3); o = k._obj("tooth", bm); o.location = (x, y, .3); C.append(o)
    bpy.context.view_layer.update(); cut(k, C, "DIFFERENCE")
def pie_tin(k):      # the pie sits in it: same origin
    turn(k, [(0, -.05), (.86, -.05), (1.12, .47), (1.30, .49), (1.33, .52), (1.30, .55), (1.09, .52), (.82, -.005), (0, -.005)], "pitin", 144, lambda a, r, z: (r + (.022 * math.cos(a * 36) if .8 < r < 1.25 and z > .1 else 0), z))
    k.torus(1.315, .03, "pitin2", T(0, 0, .53), segs=80)
MAKE = {"pie_whole": whole, "pie_cut": pie_cut, "pie_slice": pie_slice, "pie_slice_bit": pie_slice_bit, "pie_tin": pie_tin}
