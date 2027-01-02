"""Props of Never Fall Asleep First (Asleep First), clip s1 to s14, 2027-01-01. Fronts face -Y, floor at z = 0, studs; one clean piece per material, every edge rounded.
Forms read off Wikimedia Commons photos (zinc wash tub, drum kit, rural mailbox, deckchair, alarm clock). Bright orange belongs to the badge alone.
  blender -b -P scripts/blender/props/asleep_kit.py -- af_tub af_ice ...        -> library/props/<name>/<name>_rbx.glb + .json (or _parts.* for props with moving parts)
  blender -b -P scripts/blender/props/asleep_look.py -- <scene> ...              -> a picture from the card's lens side
See-through things: CLEAR below, set Transparency in Studio by hand (the json holds material and colour only)."""
import bpy, bmesh, math, random, sys, json
from pathlib import Path
from mathutils import Vector, Matrix, noise
sys.path.insert(0, str(Path(__file__).parent)); import kit; from kit import T, R; import living_kit as LK
from living_kit import cushion, loop
V = Vector; TAU = math.tau; ROOT = Path(__file__).resolve().parents[3]; MAKE, PARTS = {}, set()
P, M_, N_ = "SmoothPlastic", "Metal", "Neon"
COL = {"zinc": (M_, (150, 160, 178)), "zincrim": (M_, (196, 206, 222)), "zincdark": (M_, (92, 100, 118)), "icewater": (P, (120, 168, 206)), "ice": (P, (196, 226, 248)), "icecore": (P, (244, 250, 255))}
CLEAR = {"ice": .35, "icewater": .15}
def colours(d):
    for n, v in d.items(): COL[n] = v; kit.ROBLOX[n] = v; kit.MAT_DEFS[n] = kit._flat((.3, .3, .3), (.35, .35, .35), 4)
colours(dict(COL))
def prop(name, parts=False):
    def d(f): MAKE[name] = f; (PARTS.add(name) if parts else None); return f
    return d

# ---------- shapes
def fin(k, bm, mat, M=Matrix(), angle=38, part=None):
    """smooth skin with crisp edges over `angle` degrees"""
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = k.finish(k._obj("p", bm), mat, M, 0, 0, "X"); o.data.set_sharp_from_angle(angle=math.radians(angle))
    if part: o["part"] = part
    return o
def soft(pts, r=.04, n=4, closed=False):
    """a line with its corners rounded; a point may carry its own radius: (x, y, r)"""
    o = []; L = len(pts)
    for i, p in enumerate(pts):
        q = V(p[:2]); rr = p[2] if len(p) > 2 else r
        if not closed and i in (0, L - 1) or rr <= 0: o.append(tuple(q)); continue
        a, b = V(pts[i - 1][:2]) - q, V(pts[(i + 1) % L][:2]) - q; la, lb = a.length, b.length
        if la < 1e-6 or lb < 1e-6: continue
        a /= la; b /= lb; c = max(-1, min(1, a.dot(b))); t = math.tan(math.acos(c) / 2)
        if c < -.998: o.append(tuple(q)); continue
        cut = min(rr / max(t, 1e-3), la * .48, lb * .48); s, e = q + a * cut, q + b * cut
        for j in range(n + 1): u = j / n; o.append(tuple(s * (1 - u) ** 2 + q * 2 * u * (1 - u) + e * u * u))
    return o
def turn(k, pts, mat, M=Matrix(), segs=48, r=.03, n=4, push=None, part=None, angle=38):
    """spun form from (radius, z) points with rounded corners; push(p) moves each point: dents, ribs"""
    bm = bmesh.new(); rows = []
    for x, z in soft(pts, r, n):
        row = []
        for i in range(segs): a = TAU * i / segs; q = V((max(x, .002) * math.cos(a), max(x, .002) * math.sin(a), z)); row.append(bm.verts.new(push(q) if push else q))
        rows.append(row)
    hoop = min(pts[0][0], pts[-1][0]) > .05                                                        # a profile that never comes to the middle is a ring: closed on itself, no lid
    if hoop and (V(pts[0][:2]) - V(pts[-1][:2])).length < 1e-4: [bm.verts.remove(v) for v in rows.pop()]
    for a, b in zip(rows, rows[1:] + (rows[:1] if hoop else [])):
        for i in range(segs): bm.faces.new((a[i], a[(i + 1) % segs], b[(i + 1) % segs], b[i]))
    if not hoop: bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1])
    return fin(k, bm, mat, M, angle, part)
def puff(k, line, h, mat, M=Matrix(), part=None, n=7):
    """a padded badge: outline (x, y) round the origin, swelling to h in the middle, flat back at z = 0"""
    L = [V(p[:2]) for p in line]; bm = bmesh.new(); rows = [[bm.verts.new((*(p * u), h * (1 - u ** 2.6) ** .5)) for p in L] for u in [math.cos(i / n * math.pi / 2 * .97) for i in range(n + 1)]]; m = len(L)
    for a, b in zip(rows, rows[1:]): [bm.faces.new((a[i], a[(i + 1) % m], b[(i + 1) % m], b[i])) for i in range(m)]
    bm.faces.new(rows[-1]); bm.faces.new(rows[0][::-1]); return fin(k, bm, mat, M, 60, part)
def pipe(k, pts, r, mat, M=Matrix(), closed=False, seg=10, part=None, sub=0, flat=1.0):
    """a rod bent along points; r is one number or a function of 0..1; sub smooths the line; flat squashes it"""
    L = [V(p) for p in pts]
    if sub:
        o = []; m = len(L); g = lambda i: L[i % m] if closed else L[max(0, min(m - 1, i))]
        for i in range(m if closed else m - 1):
            a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
            for j in range(sub): u = j / sub; o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
        L = o + ([] if closed else [L[-1]])
    bm = bmesh.new(); n = len(L); rows = []; up = None
    for i, p in enumerate(L):
        d = ((L[(i + 1) % n] - L[i - 1]) if closed else (L[min(i + 1, n - 1)] - L[max(i - 1, 0)])).normalized()
        if up is None: up = V((0, 0, 1)) if abs(d.z) < .9 else V((0, 1, 0))
        s = d.cross(up).normalized(); up = s.cross(d).normalized(); q = r(i / max(1, n - 1)) if callable(r) else r
        rows.append([bm.verts.new(p + s * math.cos(t) * q + up * math.sin(t) * q * flat) for t in [j / seg * TAU for j in range(seg)]])
    for a, b in zip(rows, rows[1:] + (rows[:1] if closed else [])):
        for j in range(seg): bm.faces.new((a[j], a[(j + 1) % seg], b[(j + 1) % seg], b[j]))
    if not closed: bm.faces.new(rows[0]); bm.faces.new(rows[-1])
    return fin(k, bm, mat, M, 50, part)
def ring(k, R_, r, mat, M=Matrix(), segs=48, seg=8, part=None, a0=0, a1=360): full = a1 - a0 >= 360; n = segs; return pipe(k, [(R_ * math.cos(math.radians(a0 + (a1 - a0) * i / n)), R_ * math.sin(math.radians(a0 + (a1 - a0) * i / n)), 0) for i in range(n if full else n + 1)], r, mat, M, full, seg, part)
def slab(k, pts, h, mat, M=Matrix(), r=.06, b=.03, part=None, bn=3, angle=38):
    """a flat shape cut from a board: outline (x, y) with round corners, thickness h along z from 0, its edges bevelled by b"""
    bn = 2 if b < .05 and bn == 3 else bn; o = soft(pts, r, 5 if r > .1 else 3, True); L = [V(p) for p in o]; L = [p for i, p in enumerate(L) if (p - L[i - 1]).length > 1e-4]; n = len(L); ar = sum(L[i - 1].x * L[i].y - L[i].x * L[i - 1].y for i in range(n)); L = L if ar > 0 else L[::-1]
    nr = []
    for i in range(n): d = (L[(i + 1) % n] - L[i - 1]).normalized(); nr.append(V((d.y, -d.x)))
    bm = bmesh.new(); rows = []
    for u in range(bn + 1): a = u / bn * math.pi / 2; rows.append((b * (1 - math.sin(a)), b * (1 - math.cos(a))))
    rows = rows + [(i, h - z) for i, z in rows[::-1]]; G = [[bm.verts.new((*(p - q * i), z)) for p, q in zip(L, nr)] for i, z in rows]
    for a, c in zip(G, G[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], c[(i + 1) % n], c[i]))
    bm.faces.new(G[0][::-1]); bm.faces.new(G[-1]); return fin(k, bm, mat, M, angle, part)
def rect(w, h): return [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
def block(k, size, mat, M=Matrix(), b=.05, part=None, seg=3): o = k.box(size, mat, M, bevel=b, seg=seg); (o.__setitem__("part", part) if part else None); return o
def ball(k, r, mat, M=Matrix(), sq=(1, 1, 1), sub=3, part=None): o = k.ball(r, mat, M, sub=sub, squash=sq); (o.__setitem__("part", part) if part else None); return o
def rod(k, a, b, r, mat, part=None, seg=12): return pipe(k, [a, b], r, mat, seg=seg, part=part)
def face(M, at=(0, 0, 0)): return T(*at) @ R("X", 90) @ M                                    # a shape drawn flat (x, y) stands up and looks to -Y
UPR = R("X", 90)
def words(k, s, h, depth, mat, M=Matrix(), font="C:/Windows/Fonts/ariblk.ttf", part=None, bev=.012, space=1.0, res=4):
    """raised letters h tall, flat in x, y and centred, front to +z"""
    cu = bpy.data.curves.new("t", "FONT"); cu.body = s; cu.font = bpy.data.fonts.load(font, check_existing=True); cu.size = 1; cu.space_character = space; cu.resolution_u = res; o = bpy.data.objects.new("t", cu); k.sc.collection.objects.link(o)
    bpy.context.view_layer.update(); D = [v.co.copy() for v in o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh().vertices]; lo = V([min(v[i] for v in D) for i in range(3)]); hi = V([max(v[i] for v in D) for i in range(3)]); q = h / (hi.y - lo.y)
    cu.extrude = depth / 2 / q; cu.bevel_depth = bev / q; cu.bevel_resolution = 2; bpy.context.view_layer.update(); bm = bmesh.new(); bm.from_mesh(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()); bpy.data.objects.remove(o)
    bm.transform(Matrix.Scale(q, 4) @ T(-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, 0)); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); return fin(k, bm, mat, M, 30, part)

# ---------- s6, s8: the neighbour's tub of ice
TUB = dict(floor=.16, r0=1.92, r1=2.28, h=2.24)
def tub_r(z): return TUB["r0"] + (TUB["r1"] - TUB["r0"]) * (z / TUB["h"]) ** .9
@prop("af_tub")
def tub(k):       # 4.7 across the rim, 2.3 high, hollow; ice water inside at 1.5
    h = TUB["h"]; dent = lambda p: p + V((p.x, p.y, 0)).normalized() * (.035 * noise.noise(V((p.x * .9, p.y * .9, p.z * 1.1))) + .012 * noise.noise(p * 2.6)) * min(1, max(0, p.z / .5)) * (1 if p.z < h - .25 else .25)
    out = [(1.72, .10), (1.80, .0), (1.93, .0), (1.94, .16)]                                       # the foot ring, then the wall with its pressed bands
    for z, d in ((.20, 0), (.30, .0), (.36, .055), (.44, .055), (.50, 0), (1.42, 0), (1.48, .06), (1.57, .06), (1.63, 0), (1.72, 0), (1.78, .06), (1.87, .06), (1.93, 0), (h - .08, 0)): out.append((tub_r(z) + d, z))
    inn = [(tub_r(z) - .06, z) for z in (h - .08, 1.2, .4)] + [(1.78, .16), (.01, .16)]; turn(k, [(.01, .10)] + out + inn, "zinc", segs=96, r=.035, n=3, push=dent)
    turn(k, [(TUB["r1"] + .11 * math.cos(a) - .01, h + .0 + .085 * math.sin(a)) for a in [i / 14 * TAU for i in range(15)]], "zincrim", segs=96, r=0)                                     # the rolled rim
    for s in (-1, 1):                                                                             # riveted ears and hanging grips, left and right
        A = R("Z", 0 if s > 0 else 180); r = tub_r(1.66)
        for y in (-.42, .42): slab(k, [(-.16, -.2), (.16, -.2), (.16, .2), (-.16, .2)], .09, "zincrim", A @ T(r + .02, y, 1.67) @ R("Z", math.degrees(y / r)) @ R("Y", 84) @ R("Z", 90), r=.12, b=.03); [ball(k, .045, "zincdark", A @ T(r + .115, y + dy, 1.67 + dz), (.6, 1, 1), 2) for dy, dz in ((-.08, .1), (.08, .1), (-.08, -.1), (.08, -.1))]; ring(k, .1, .035, "zincdark", A @ T(r + .15, y, 1.64) @ R("X", 90), 16, 8)
        pipe(k, [(r + .16, -.42, 1.60), (r + .24, -.46, 1.42), (r + .30, -.34, 1.22), (r + .31, 0, 1.15), (r + .30, .34, 1.22), (r + .24, .46, 1.42), (r + .16, .42, 1.60)], .052, "zincrim", A, sub=6, seg=10); turn(k, [(.01, -.27), (.085, -.27), (.1, 0), (.085, .27), (.01, .27)], "zincdark", A @ T(r + .31, 0, 1.15) @ R("X", 90), segs=16)
    a = -62; c = R("Z", a)                                                                         # the folded seam with its rivets
    pipe(k, [(tub_r(z) + .03, 0, z) for z in (.5, .8, 1.1, 1.4)], .05, "zincrim", c, seg=8, flat=1.5)
    for i in range(6): z = .56 + i * .17; [ball(k, .032, "zincdark", c @ T(tub_r(z) + .05, s * .13, z), (.7, 1, 1), 2) for s in (-1, 1)]
    slab(k, [(-.42, -.2), (.42, -.2), (.42, .2), (-.42, .2)], .05, "zincrim", T(0, -tub_r(.98) - .0, .98) @ R("X", 98), r=.09, b=.018); words(k, "No. 3", .2, .03, "zincdark", T(0, -tub_r(.98) - .055, .985) @ R("X", 98), bev=.006)     # the maker's plate
    turn(k, [(.01, 1.3), (2.05, 1.3), (2.09, 1.46), (1.2, 1.5), (.01, 1.5)], "icewater", segs=64, r=0)
CUBE = []
def cubemesh(seed, n=3):
    """one melting ice cube, half a stud: round corners, a hollow in one side"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=n, use_grid_fill=True); o = V((seed * 9.1, 0, 0)); w = 9
    for v in bm.verts:
        p = V([math.copysign(abs(c) ** .38, c) for c in v.co]); q = (abs(p.x) ** w + abs(p.y) ** w + abs(p.z) ** w) ** (1 / w); p = p / q; p *= 1 + .07 * noise.noise(p * 1.3 + o); dimple = math.exp(-(p.x ** 2 + p.y ** 2) / .22) if p.z > .5 else 0; p.z -= .3 * dimple; v.co = p * .21
    return bm
def ice_sim(n=165, seed=5, steps=280):
    """drops n cubes round a sitting body and lets them settle: [(matrix, scale)]"""
    sc = bpy.context.scene; rnd = random.Random(seed); bpy.ops.rigidbody.world_add(); sc.rigidbody_world.point_cache.frame_end = steps; sc.frame_start = 1; sc.frame_end = steps; sc.rigidbody_world.substeps_per_frame = 12; made = []
    def body(bm, kind, shape, loc=(0, 0, 0)):
        me = bpy.data.meshes.new("s"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("s", me); o.location = loc; sc.collection.objects.link(o); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_add(type=kind); o.select_set(False); o.rigid_body.collision_shape = shape; o.rigid_body.friction = .12; o.rigid_body.restitution = .05; o.rigid_body.use_margin = True; o.rigid_body.collision_margin = .004; made.append(o); return o
    h = TUB["h"]; bm = bmesh.new(); pro = [(.01, 1.5), (2.1, 1.5), (2.2, h + .06), (2.4, h + .06), (2.02, 0), (.01, 0)]; rows = [[bm.verts.new((r * math.cos(i / 40 * TAU), r * math.sin(i / 40 * TAU), z)) for i in range(40)] for r, z in pro]
    for a, b in zip(rows, rows[1:]): [bm.faces.new((a[i], a[(i + 1) % 40], b[(i + 1) % 40], b[i])) for i in range(40)]
    body(bm, "PASSIVE", "MESH"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(24, 24, .5), verts=bm.verts); body(bm, "PASSIVE", "BOX", (0, 0, -.25))
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=1.12, radius2=.9, depth=60); body(bm, "PASSIVE", "MESH", (0, -.1, 30))                                            # where he sits
    bm = bmesh.new(); W = [[bm.verts.new((r * math.cos(i / 40 * TAU), r * math.sin(i / 40 * TAU), z)) for i in range(40)] for r, z in ((2.2, h + .1), (2.2, 40), (2.6, 40), (2.6, h + .1))]           # a chimney over the rim while they fall, then it is lifted off and the top ones tumble out
    for a, b in zip(W, W[1:] + W[:1]): [bm.faces.new((a[i], a[(i + 1) % 40], b[(i + 1) % 40], b[i])) for i in range(40)]
    c = body(bm, "PASSIVE", "MESH"); c.rigid_body.kinematic = True; c.keyframe_insert("location", frame=150); c.location.z = 60; c.keyframe_insert("location", frame=165); L = []
    for i in range(n):
        while True:
            a, d = rnd.random() * TAU, rnd.uniform(1.38, 1.85); x, y = d * math.cos(a), d * math.sin(a)
            if d > 1.38: break
        s = rnd.uniform(.85, 1.25); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=.41 * s); o = body(bm, "ACTIVE", "BOX", (x, y, 2.6 + i * .12)); o.rotation_euler = [rnd.random() * 3 for _ in range(3)]; L.append((o, s))
    for f in range(1, steps + 1): sc.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get(); out = [(o.evaluated_get(dg).matrix_world.copy(), s) for o, s in L]; bpy.ops.rigidbody.world_remove()
    for o in made: bpy.data.objects.remove(o)
    return out
def put_ice(k, L):
    a, b = bmesh.new(), bmesh.new()
    for i, (m, s) in enumerate(L):
        q = cubemesh(i, 3); q.transform(m @ Matrix.Scale(s, 4)); me = bpy.data.meshes.new("q"); q.to_mesh(me); q.free(); a.from_mesh(me)
        q = bmesh.new(); bmesh.ops.create_icosphere(q, subdivisions=1, radius=.12)
        for v in q.verts: v.co *= 1 + 1.1 * noise.noise(v.co * 11 + V((i * 3.3, 0, 0))); v.co.y *= .55
        q.transform(m @ Matrix.Scale(s, 4)); q.to_mesh(me); q.free(); b.from_mesh(me)
    fin(k, a, "ice", angle=180); fin(k, b, "icecore", angle=180)
@prop("af_ice")
def ice(k): L = [q for q in ice_sim() if V(q[0].translation.xy).length < 2.45 and q[0].translation.z > 1.3]; print("ice in the tub", len(L), "top", max(q[0].translation.z for q in L)); L.sort(key=lambda q: q[0].translation.z); put_ice(k, [q for q in L if q[0].translation.z < 2.95][:103])
@prop("af_ice_spill")
def spill(k):     # a dozen that slid over the rim, lying on flat ground round the tub (same origin as af_tub), most on the lens side
    q = random.Random(4); L = []
    while len(L) < 13:
        a = math.radians(q.gauss(-50, 62)); d = 2.35 + abs(q.gauss(0, .9)) + .15; p = V((d * math.cos(a), d * math.sin(a), 0))
        if all((p - m.translation.xy.to_3d()).length > .55 for m, _ in L): z = q.uniform(.7, 1.15); L.append((T(p.x, p.y, .2 * z) @ R("Z", q.uniform(0, 90)) @ R("X", q.choice((0, 90))), z))
    put_ice(k, L)
@prop("af_ice_cube")
def one(k): put_ice(k, [(Matrix(), 1.1)])


# ---------- s8: her giant drum kit. Player at +Y, the star looks to -Y
colours({"shell": (P, (212, 62, 118)), "shelldark": (P, (128, 30, 76)), "skin": (P, (246, 246, 238)), "skinworn": (P, (206, 208, 212)), "chrome": (M_, (208, 216, 234)), "steeldark": (M_, (96, 102, 122)), "cym": (M_, (232, 214, 150)), "mint": (P, (126, 226, 200)), "mintdark": (P, (58, 142, 128)), "black": (P, (34, 32, 44)), "bulb": (N_, (236, 255, 246)), "stick": (P, (232, 206, 164)), "seatblue": (P, (74, 82, 150)), "seatpipe": (P, (226, 230, 244))})
def drum(k, d, h, M, lugs=8, claws=False, worn=True, part="drums", feet=False):
    """d across, h deep, along z, struck side up: shell with two inlaid lines, hoops, skins, lugs and tuning rods"""
    r = d / 2; g = .018
    turn(k, [(.01, .02), (r - .03, .02), (r, .06), (r, h * .5 - .16), (r - g, h * .5 - .15), (r - g, h * .5 - .11), (r, h * .5 - .10), (r, h * .5 + .10), (r - g, h * .5 + .11), (r - g, h * .5 + .15), (r, h * .5 + .16), (r, h - .06), (r - .03, h - .02), (.01, h - .02)], "shell", M, 72, .012, 2, part=part)
    for z, s in ((0, -1), (h, 1)):
        F = M @ T(0, 0, z) @ (Matrix() if s > 0 else R("X", 180)); w = .30 if claws else .17
        turn(k, [(.01, .035), (r * .55, .03), (r - .10, .0), (r - .02, -.02), (r - .02, -.06), (.01, -.06)], "skin", F, 72, .01, 2, part=part)
        if claws: turn(k, [(r - .03, -w), (r + .13, -w), (r + .13, .10), (r - .03, .10), (r - .03, -w)], "shelldark", F, 72, .03, 3, part=part); ring(k, r + .135, .022, "skin", F @ T(0, 0, -w * .36), 72, 6, part)
        else: turn(k, [(r + .0, -w), (r + .07, -w), (r + .065, .04), (r + .10, .09), (r + .03, .12), (r - .02, .06), (r, -w)], "chrome", F, 72, .015, 2, part=part)
        if worn and s > 0: turn(k, [(.01, .046), (r * .34, .043), (r * .36, .025), (.01, .02)], "skinworn", F, 40, .005, 2, part=part)
    for i in range(lugs):
        A = M @ R("Z", 360 * (i + .5) / lugs); o = r + (.17 if claws else .085); q = .30 if h < 2 else .42
        for z0, z1, s in ((h * .5 + .2, h + .06, 1), (h * .5 - .2, -.06, -1)):
            zz = h * .5 + s * (h * .5 - q * .9) * .62; slab(k, rect(.17, q), .14, "chrome", A @ T(r - .02, 0, zz) @ R("Y", 90) @ R("Z", 90), .08, .045, part, 3)
            pipe(k, [(o, 0, zz), (o, 0, z1)], .026, "chrome", A, seg=8, part=part); k_ = A @ T(o, 0, z1 + s * (.05 if claws else -.02)); block(k, (.085, .085, .13), "chrome", k_, .02, part, 2)
            if claws: block(k, (.24, .17, .10), "chrome", A @ T(r + .10, 0, z1 + s * .07), .035, part)
    slab(k, [(-.2, -.13), (.2, -.13), (.2, .13), (-.2, .13)], .03, "chrome", M @ R("Z", -90) @ T(r - .004, 0, h * .5) @ R("Y", 90) @ R("Z", 90), .12, .01, part); slab(k, [(-.12, -.05), (.12, -.05), (.12, .05), (-.12, .05)], .012, "shelldark", M @ R("Z", -90) @ T(r + .024, 0, h * .5) @ R("Y", 90) @ R("Z", 90), .04, .004, part)
def tripod(k, x, y, h, rad=1.15, a0=20, part="stands", top=.045):
    """a double braced stand: three pairs of flat legs, rubber feet, two tubes with a collar and a wing nut"""
    C = T(x, y, 0); rod(k, (x, y, .28), (x, y, h * .55), .075, "chrome", part); rod(k, (x, y, h * .5), (x, y, h), top, "chrome", part)
    for z in (h * .55, 1.45, .55): turn(k, [(.01, -.1), (.12, -.1), (.13, 0), (.12, .1), (.01, .1)], "steeldark", C @ T(0, 0, z), segs=20, part=part)
    for s in (-1, 1): slab(k, [(0, -.03), (.16, -.08), (.16, .08), (0, .03)], .035, "chrome", C @ T(.1, 0, h * .55) @ R("X", 90) @ R("Z", 35 * s), .04, .01, part)
    for i in range(3):
        A = C @ R("Z", a0 + i * 120)
        for s in (-1, 1): pipe(k, [(.1, s * .07, 1.45), (rad * .55, s * .07, .78), (rad, s * .07, .1)], .032, "chrome", A, seg=8, part=part, flat=.6); pipe(k, [(.1, s * .07, .55), (rad * .55, s * .07, .78)], .028, "chrome", A, seg=8, part=part, flat=.6)
        ball(k, .12, "black", A @ T(rad, 0, .1), (1.15, 1, .85), 3, part); ball(k, .05, "steeldark", A @ T(rad * .55, 0, .78), (1, 2.1, 1), 2, part)
def cymbal(k, r, M, part): turn(k, [(.03, .20), (.12, .21), (.24, .17), (.30, .09), (r * .6, .03), (r - .02, -.06), (r, -.075), (r - .02, -.09), (r * .6, -.005), (.30, .05), (.2, .12), (.03, .14)], "cym", M, 80, .02, 2, push=lambda p: p + V((0, 0, .006 * math.sin(p.xy.length * 62) * (1 if p.xy.length > .34 else 0))), part=part)
def cym_top(k, M, part="stands"): turn(k, [(.01, .2), (.1, .2), (.11, .28), (.01, .28)], "black", M, segs=18, part=part); turn(k, [(.01, .28), (.07, .28), (.06, .42), (.01, .42)], "steeldark", M, segs=16, part=part); [slab(k, [(0, -.03), (.16, -.07), (.16, .09), (0, .04)], .03, "chrome", M @ T(.03, .015, .34) @ R("X", 90) if s > 0 else M @ T(-.03, -.015, .34) @ R("Z", 180) @ R("X", 90), .04, .01, part) for s in (-1, 1)]
def star(r, q=.5, n=5, a0=90, rr=.06): return [(r * (1 if i % 2 == 0 else q) * math.cos(math.radians(a0 + 180 * i / n)), r * (1 if i % 2 == 0 else q) * math.sin(math.radians(a0 + 180 * i / n)), rr) for i in range(2 * n)]
@prop("af_drumkit", True)
def kit_(k):      # 10 wide, 7.6 tall; bass drum 4.7 across
    F = T(0, 1.15, 2.52) @ UPR; drum(k, 4.7, 2.3, F, 10, claws=True, worn=False, part="bass")                     # z of the drum runs to -Y: its front skin is the far end
    f = -1.15 - .075; slab(k, star(1.5, .5, rr=.16), .05, "mint", T(0, f + .03, 2.5) @ R("X", 90), .16, .02, "bass"); ring(k, 1.78, .035, "mintdark", T(0, f + .03, 2.52) @ UPR, 72, 8, "bass"); slab(k, star(.72, .5, rr=.08), .03, "skin", T(0, f - .015, 2.49) @ R("X", 90), .08, .012, "bass")
    for s in (-1, 1): pipe(k, [(s * 2.05, -.35, 1.25), (s * 2.5, -.75, .6), (s * 2.85, -1.05, .1)], .06, "chrome", sub=3, part="stands"); ball(k, .13, "black", T(s * 2.86, -1.06, .1), part="stands"); turn(k, [(.01, -.12), (.13, -.12), (.13, .12), (.01, .12)], "steeldark", T(s * 2.1, -.39, 1.2) @ R("X", 45), segs=18, part="stands")
    for s in (-1, 1):                                                                              # two toms on a post, tipped to the player
        M = T(s * 1.48, .15, 5.15) @ R("X", -20) @ R("Y", s * 7); drum(k, 2.3 if s > 0 else 2.15, 1.55 if s > 0 else 1.4, M, 6, part="tomL" if s < 0 else "tomR"); pipe(k, [(s * .22, .35, 5.1), (s * .3, .35, 5.65), (s * .6, .3, 5.72)], .07, "chrome", sub=4, part="stands"); turn(k, [(.01, -.12), (.14, -.12), (.14, .12), (.01, .12)], "steeldark", T(s * .26, .35, 5.45), segs=18, part="stands")
    rod(k, (-.22, .35, 4.75), (-.22, .35, 5.3), .075, "chrome", "stands"); rod(k, (.22, .35, 4.75), (.22, .35, 5.3), .075, "chrome", "stands"); block(k, (.85, .5, .16), "steeldark", T(0, .35, 4.94), .05, "stands")
    M = T(-3.35, 2.1, .75); drum(k, 2.8, 2.7, M, 8, part="floor")                                                  # floor tom on three legs (left as the lens sees it)
    for a in (90, 210, 330): c, q = math.cos(math.radians(a + 22)), math.sin(math.radians(a + 22)); r = 1.52; pipe(k, [(-3.35 + r * c, 2.1 + r * q, 2.6), (-3.35 + r * c, 2.1 + r * q, .7), (-3.35 + (r + .18) * c, 2.1 + (r + .18) * q, .12)], .055, "chrome", part="stands"); ball(k, .12, "black", T(-3.35 + (r + .19) * c, 2.1 + (r + .19) * q, .11), part="stands"); block(k, (.3, .26, .3), "steeldark", T(-3.35 + 1.47 * c, 2.1 + 1.47 * q, 1.9) @ R("Z", a + 22), .06, "stands")
    M = T(1.85, 2.75, 2.55) @ R("X", -6); drum(k, 2.3, .95, M, 8, part="snare"); tripod(k, 1.85, 2.75, 2.2, .95, 50)        # snare on its basket
    for a in range(3): pipe(k, [(1.85, 2.75, 2.1), (1.85 + .8 * math.cos(a * 2.094), 2.75 + .8 * math.sin(a * 2.094), 2.38), (1.85 + 1.2 * math.cos(a * 2.094), 2.75 + 1.2 * math.sin(a * 2.094), 2.52), (1.85 + 1.24 * math.cos(a * 2.094), 2.75 + 1.24 * math.sin(a * 2.094), 2.75)], .04, "chrome", part="stands")
    k.pivots = {}
    for n, x, y, z, r, rx, ry in (("cymL", -3.75, .55, 7.15, 1.65, -14, 10), ("cymR", 3.55, .35, 7.45, 1.8, -14, -10)):
        tripod(k, x, y, z - .25, 1.2, 75 if x < 0 else 45); M = T(x, y, z) @ R("X", rx) @ R("Y", ry); turn(k, [(.01, -.16), (.13, -.16), (.13, -.02), (.01, -.02)], "steeldark", M, segs=20, part="stands"); cymbal(k, r, M, n); cym_top(k, M); k.pivots[n] = {"at": [x, y, z], "axis": [1, 0, 0]}
    x, y, z = 3.75, 2.55, 4.15; tripod(k, x, y, z + .75, .95, 10, top=.035)                            # hi-hat
    cymbal(k, 1.12, T(x, y, z + .16), "hat"); cymbal(k, 1.12, T(x, y, z - .02) @ R("X", 180), "hat"); turn(k, [(.01, .36), (.12, .36), (.12, .56), (.01, .56)], "steeldark", T(x, y, z), segs=18, part="stands"); k.pivots["hat"] = {"at": [x, y, z], "axis": [1, 0, 0]}; slab(k, rect(.34, 1.15), .07, "chrome", T(x, y + .85, .22) @ R("X", 12), .06, .02, "stands")
    slab(k, rect(.46, 1.3), .08, "chrome", T(0, 2.1, .25) @ R("X", 14), .08, .025, "stands"); slab(k, rect(.7, 1.5), .06, "steeldark", T(0, 2.05, .03), .08, .02, "stands"); [rod(k, (s * .3, 1.5, .05), (s * .3, 1.5, 1.5), .05, "chrome", "stands") for s in (-1, 1)]; rod(k, (-.36, 1.5, 1.5), (.36, 1.5, 1.5), .05, "chrome", "stands"); rod(k, (0, 1.5, 1.5), (0, 1.32, 2.5), .035, "chrome", "stands"); turn(k, [(.01, -.16), (.14, -.16), (.17, 0), (.14, .16), (.01, .16)], "skin", T(0, 1.34, 2.52) @ UPR, segs=20, part="stands")
@prop("af_throne")
def throne(k):    # her stool, wound up as far as it goes: seat top 4.85, so a tiny woman sees over the kit and her feet hang
    for i in range(3): A = R("Z", 30 + i * 120); pipe(k, [(.08, 0, 1.7), (.75, 0, .85), (1.2, 0, .1)], .055, "chrome", A, seg=10, flat=.7); ball(k, .13, "black", A @ T(1.2, 0, .1)); pipe(k, [(.08, 0, .7), (.75, 0, .85)], .04, "chrome", A, seg=8)
    rod(k, (0, 0, .5), (0, 0, 2.3), .1, "chrome"); rod(k, (0, 0, 2.2), (0, 0, 4.5), .075, "steeldark"); turn(k, [(.01, -.1), (.16, -.1), (.16, .12), (.01, .12)], "steeldark", T(0, 0, 2.3), segs=20); slab(k, [(0, -.03), (.2, -.09), (.2, .09), (0, .03)], .04, "chrome", T(.12, 0, 2.3) @ UPR, .05, .012)
    turn(k, [(.01, 4.45), (.9, 4.45), (1.02, 4.55), (1.04, 4.71), (.95, 4.85), (.5, 4.82), (.01, 4.77)], "seatblue", segs=56, r=.07, n=5, push=lambda p: p + V((0, 0, .02 * noise.noise(p * 2.2)))); ring(k, 1.045, .035, "seatpipe", T(0, 0, 4.6), 56, 8); ball(k, .09, "seatpipe", T(0, 0, 4.77), (1, 1, .5))
@prop("af_stick")
def stick(k):     # 1.9 long along z, butt at 0, tip up
    turn(k, [(.01, 0), (.06, .01), (.078, .08), (.075, 1.2), (.035, 1.72), (.034, 1.74), (.06, 1.8), (.05, 1.88), (.01, 1.92)], "stick", segs=18, r=.02)
@prop("af_lawn_lamp")
def lawnlamp(k):  # an indoor reading lamp carried out on the grass; the light sits at (0, -1.35, 5.55) and looks down to -Y
    turn(k, [(.01, 0), (.95, 0), (1.0, .08), (.92, .2), (.3, .3), (.12, .5), (.01, .5)], "mintdark", segs=56, r=.05, n=5); rod(k, (0, 0, .4), (0, 0, 3.1), .085, "chrome"); turn(k, [(.01, -.12), (.14, -.12), (.15, 0), (.14, .12), (.01, .12)], "steeldark", T(0, 0, 3.05), segs=24)
    pipe(k, [(0, 0, 3.0), (0, .02, 4.6), (0, -.12, 5.7), (0, -.6, 6.25), (0, -1.05, 6.15)], .06, "chrome", sub=8, seg=12); M = T(0, -1.2, 5.95) @ R("X", -28)
    turn(k, [(.1, .28), (.2, .24), (.3, .1), (.42, -.05), (.95, -.72), (.93, -.74), (.36, -.06), (.1, .1)], "mint", M, 64, .03, 4); ring(k, .945, .03, "chrome", M @ T(0, 0, -.725), 64, 8); ball(k, .27, "bulb", M @ T(0, 0, -.38), (1, 1, 1.2)); turn(k, [(.01, -.22), (.13, -.22), (.13, .02), (.01, .02)], "steeldark", M, segs=24)
    for i in range(5): slab(k, rect(.05, .17), .02, "mintdark", M @ R("Z", i * 72 + 20) @ T(.34, 0, .06) @ R("Y", 48), .02, .005)
    pipe(k, [(0, .9, .12), (.25, 1.5, .05), (-.25, 2.1, .05), (.3, 2.8, .05), (.1, 3.6, .05), (.6, 4.4, .05)], .04, "black", sub=8, seg=8); rod(k, (.1, -1.2, 5.3), (.1, -1.2, 5.0), .012, "chrome"); ball(k, .045, "chrome", T(.1, -1.2, 4.97))

# ---------- THE BADGE. Centre at the origin, front to -Y. "flap" swings up on the two brads; behind it the pocket for the folded list
colours({"badge": (P, (255, 122, 0)), "badgeback": (P, (206, 82, 0)), "badgethread": (P, (255, 196, 120)), "badgeink": (P, (16, 14, 20)), "badgelining": (P, (250, 236, 208)), "badgeclip": (M_, (150, 156, 176)), "badgeclipdark": (M_, (70, 72, 90))})
def stitches(k, pts, y, mat, part, gap=.115, l=.072, r=.0135):
    L = [V(p) for p in soft(pts, .15, 6, True)]; d = [0]
    for i in range(len(L)): d.append(d[-1] + (L[(i + 1) % len(L)] - L[i]).length)
    n = round(d[-1] / gap)
    def at(s):
        s %= d[-1]; i = next(i for i in range(len(L)) if d[i + 1] >= s); u = (s - d[i]) / max(1e-6, d[i + 1] - d[i]); return L[i].lerp(L[(i + 1) % len(L)], u)
    for i in range(n): a, b, c = (at(i * d[-1] / n + q) for q in (-l / 2, 0, l / 2)); pipe(k, [(a.x, y + .006, a.y), (b.x, y - r, b.y), (c.x, y + .006, c.y)], r, mat, seg=6, part=part)
@prop("af_badge", True)
def badge(k):     # 2.06 x 1.46, .2 deep
    slab(k, rect(2.06, 1.46), .075, "badgeback", T(0, .0, 0) @ UPR, .17, .03, "back"); k.pieces[-1].matrix_world = T(0, .085, 0) @ UPR; slab(k, rect(1.72, 1.12), .012, "badgelining", T(0, .016, -.03) @ UPR, .1, .005, "back")
    slab(k, [(-.84, -.62), (.84, -.62), (.84, .02), (.5, .06), (0, -.02), (-.5, .06), (-.84, .02)], .02, "badgeback", T(0, .006, 0) @ UPR, .08, .008, "back")                                     # the pocket
    stitches(k, [(-.79, -.57), (.79, -.57), (.79, .0), (.5, .02), (0, -.06), (-.5, .02), (-.79, .0)], -.013, "badgethread", "back")
    slab(k, rect(1.99, 1.39), .085, "badge", T(0, -.022, 0) @ UPR, .16, .035, "flap"); stitches(k, rect(1.86, 1.26), -.108, "badgethread", "flap")
    stitches(k, rect(1.86, 1.26), .0915, "badgethread", "back", r=-.0135); slab(k, rect(.62, .34), .012, "badgelining", T(.52, .098, -.38) @ R("X", -90) , .05, .004, "back")     # seen when he turns it over (s30)
    for ch, x, w, a, z in (("M", -.575, .60, 2, -.075), ("A", .035, .54, -2, -.06), ("X", .615, .50, 3, -.075)):                                                     # huge, a finger of orange between them
        words(k, ch, .88, .07, "badgeink", part="flap", bev=.02, res=6); o = k.pieces[-1]; X = [v.co.x for v in o.data.vertices]; o.matrix_world = T(x, -.118, z) @ R("Y", a) @ UPR @ Matrix.Diagonal((w / (max(X) - min(X)), 1, 1, 1))
    for s in (-1, 1): turn(k, [(.01, .0), (.075, .0), (.06, .03), (.01, .045)], "badgeclip", T(s * .78, -.106, .585) @ UPR, segs=20, r=.012, part="flap")
    # the big safety pin that holds it on the wool: coil left, cap right, its lower wire goes in and out of the felt
    y, z = -.15, .615; pipe(k, [(.43, y, z + .14), (-.40, y, z + .13), (-.52, y, z + .10), (-.55, y, z + .03), (-.48, y, z - .03), (-.41, y, z + .03), (-.47, y - .03, z + .09), (-.53, y - .03, z + .02), (-.44, y - .03, z - .045), (-.30, y, z - .05), (.1, y + .02, z - .06), (.43, y, z - .02)], .026, "badgeclip", sub=6, seg=10, part="back")
    slab(k, [(.36, z - .1), (.55, z - .07), (.60, z + .06), (.55, z + .19), (.36, z + .22)], .09, "badgeclip", T(0, y + .045, 0) @ UPR, .07, .03, "back"); rod(k, (-.33, y + .07, z + .13), (-.33, .09, z + .13), .03, "badgeclip", "back"); rod(k, (.25, y + .07, z + .14), (.25, .09, z + .14), .03, "badgeclip", "back")
    k.pivots = {"flap": {"at": [0, -.03, .67], "axis": [1, 0, 0]}}

# ---------- STREET
colours({"boxblue": (P, (156, 172, 222)), "boxdark": (P, (104, 116, 176)), "inside": (P, (24, 24, 40)), "postwood": ("Wood", (150, 136, 150)), "white": (P, (240, 242, 248)), "canvas": (P, (120, 206, 192)), "canvasw": (P, (242, 244, 244)), "frame": ("Wood", (196, 176, 152)), "glowmint": (N_, (222, 255, 242)), "iron": (P, (58, 56, 82)), "tin": (M_, (146, 152, 176)), "coffee": (P, (74, 46, 36)), "foam": (P, (196, 160, 124)), "milk": (P, (252, 250, 242)), "mugblue": (P, (84, 108, 196)), "mugdark": (P, (58, 74, 150)), "starcream": (P, (252, 244, 202)), "clockmint": (P, (112, 204, 190)), "clockface": (P, (252, 252, 244)), "ink": (P, (30, 30, 48)), "slipblue": (P, (110, 142, 206)), "slipdark": (P, (70, 92, 156)), "fleece": (P, (246, 240, 228)), "drip": (P, (190, 228, 250))})
def recolour(k, m, drop=()):
    for o in list(k.pieces):
        n = o.data.materials[0].name.split(".")[0]
        if n in drop: k.pieces.remove(o); bpy.data.objects.remove(o)
        elif n in m: o.data.materials[0] = k.mat(m[n])
def wrap(o, r, M):
    """bends a flat piece (front +z) round a cylinder of radius r standing on z, then places it by M"""
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    for _ in range(3): bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > r * .22], cuts=1); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    bm.to_mesh(o.data); bm.free()
    for v in o.data.vertices: p = o.matrix_world @ v.co; a = p.x / r; q = r + p.z; v.co = (q * math.sin(a), -q * math.cos(a), p.y)
    o.matrix_world = M; return o
def arch(w, h, n=26): r = w / 2; return [(-r, 0, .05), *[(-r * math.cos(math.pi * i / n), h + r * math.sin(math.pi * i / n), 0) for i in range(n + 1)], (r, 0, .05)]
@prop("af_mailbox", True)
def mailbox(k):   # 4.95 to the top of the raised flag; the box 1.2 wide, 2.1 long, its door to -Y
    z = 3.1; A = lambda y: T(0, y, z) @ UPR; slab(k, arch(1.16, .55), 2.0, "boxblue", A(1.0), 0, .03, "body", angle=30); slab(k, arch(1.02, .5), .03, "inside", A(-.985) @ T(0, .05, 0), 0, .005, "body")
    for y in (-.93, .93, .28, -.32): L = [(x, y, z + q) for x, q, *_ in arch(1.19 if abs(y) > .9 else 1.17, .55)]; pipe(k, L, .045 if abs(y) > .9 else .022, "boxblue", seg=8, part="body")
    for sx in (-1, 1): [ball(k, .035, "boxdark", T(sx * .59, y, z + q), (.5, 1, 1), 2, "body") for y in (-.78, .78) for q in (.12, .5)]
    slab(k, arch(1.24, .55), .07, "boxblue", A(-1.02), 0, .025, "door", angle=30); pipe(k, [(x * .8, -1.10, z + .07 + q * .8) for x, q, *_ in arch(1.16, .55)], .025, "boxdark", seg=8, part="door", closed=True)
    slab(k, [(-.1, 0), (.1, 0), (.1, .22), (-.1, .22)], .05, "tin", T(0, -1.09, z + .96) @ UPR, .05, .015, "door"); pipe(k, [(-.05, -1.13, z + 1.07), (-.05, -1.24, z + 1.05), (.05, -1.24, z + 1.05), (.05, -1.13, z + 1.07)], .025, "tin", sub=4, seg=8, part="door")
    words(k, "12", .36, .035, "white", T(0, -1.105, z + .46) @ UPR, part="door", bev=.008); words(k, "12", .36, .03, "white", T(-.585, -.02, z + .33) @ R("Z", -90) @ UPR, part="body", bev=.008)
    for sx in (-1, 1): turn(k, [(.01, -.1), (.04, -.1), (.04, .1), (.01, .1)], "tin", T(sx * .45, -1.06, z + .02) @ R("Y", 90), segs=12, part="door")
    slab(k, [(-.05, -.08), (.05, -.08), (.05, .92, .02), (.62, .92, .05), (.50, 1.10, .03), (.62, 1.28, .05), (-.05, 1.28, .04)], .05, "white", T(.60, -.3, z + .42) @ R("Z", 90) @ UPR, .04, .012, "flag"); turn(k, [(.01, 0), (.1, 0), (.1, .1), (.01, .1)], "tin", T(.58, -.3, z + .42) @ R("Y", 90), segs=20, part="flag", r=.02)
    block(k, (1.3, 2.05, .14), "postwood", T(0, 0, z - .08), .04, "body"); block(k, (.44, .44, 3.02), "postwood", T(0, .1, 1.5), .05, "body"); block(k, (.36, 1.7, .26), "postwood", T(0, 0, z - .27), .04, "body")
    for s_ in (-1, 1): o = k.beam((0, .1 + s_ * .12, 1.95), (0, .1 + s_ * .72, z - .32), .26, .2, "postwood", bevel=.04); o["part"] = "body"
    for q in (.32, .75): [ball(k, .04, "tin", T(sx * .23, .1 , 2.9 - q), (.5, 1, 1), 2, "body") for sx in (-1, 1)]
    k.pivots = {"door": {"at": [0, -1.06, z + .02], "axis": [1, 0, 0]}, "flag": {"at": [.62, -.3, z + .42], "axis": [1, 0, 0]}}
@prop("af_deckchair")
def deckchair(k): # striped canvas on two folding frames; faces -Y; the sling's low point 1.35 up; 2.7 wide
    w = 1.25; top, front = V((1.55, 3.95)), V((-1.45, 1.72))                                       # (y, z)
    for s_ in (-1, 1):
        for a, b, x in (((-1.45, .06), (1.6, 4.06), w + .14), ((1.45, .06), (-1.55, 1.86), w)): L = (V(b) - V(a)).length; an = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); slab(k, [(-.1, -.11), (L + .05, -.11), (L + .05, .11), (-.1, .11)], .13, "frame", T(s_ * x - .065, a[0], a[1]) @ R("X", an) @ R("Z", 90) @ UPR, .09, .025)
        o = k.beam((s_ * (w + .28), .62, 2.78), (s_ * (w + .28), 1.3, .24), .1, .16, "frame", bevel=.03); [turn(k, [(.01, -.06), (.075, -.06), (.09, 0), (.01, .05)], "chrome", T(s_ * (w + .3), y, z) @ R("Y", 90 * s_), segs=16) for y, z in ((.1, 2.1), (.62, 2.78))]
        block(k, (.13, 1.5, .17), "frame", T(s_ * (w + .05), -.1, 2.62) @ R("X", 3), .05); rod(k, (s_ * (w + .05), -.72, 1.45), (s_ * (w + .05), -.72, 2.55), .05, "frame")
    for y, z, x in ((1.55, 3.95, w + .2), (-1.48, 1.76, w + .06), (-1.3, .26, w + .2), (1.3, .22, w + .32)): rod(k, (-x, y, z), (x, y, z), .075, "frame", seg=14)
    N = 7; W = w * 1.84 / N; P_ = [(1.47, 4.02), (1.64, 4.03), (1.64, 3.9), (1.05, 2.72), (.35, 1.62), (-.35, 1.36), (-1.0, 1.52), (-1.42, 1.66), (-1.58, 1.72), (-1.52, 1.86), (-1.40, 1.84)]
    from mathutils import geometry
    def line(d):
        o = [];  L = [V(q) for q in P_]
        for i in range(len(L) - 1):
            a, b, c, e = L[max(0, i - 1)], L[i], L[i + 1], L[min(len(L) - 1, i + 2)]
            for j in range(6): u = j / 6; o.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - e) * u * u + (3 * b - a - 3 * c + e) * u ** 3))
        o.append(L[-1]); return [q + V((-(o[min(len(o) - 1, i + 1)] - o[max(0, i - 1)]).y, (o[min(len(o) - 1, i + 1)] - o[max(0, i - 1)]).x)).normalized() * d for i, q in enumerate(o)]
    A, B_ = line(.022), line(-.022)
    for i in range(N):
        x0, x1 = -N * W / 2 + i * W, -N * W / 2 + (i + 1) * W; bm = bmesh.new(); sag = lambda x, j: -.07 * (1 - (x / (N * W / 2)) ** 2) * math.sin(math.pi * j / (len(A) - 1)); rows = [[bm.verts.new((x, q.x, q.y + sag(x, j))) for x, q in ((x0, A[j]), ((x0 + x1) / 2, A[j]), (x1, A[j]), (x1, B_[j]), ((x0 + x1) / 2, B_[j]), (x0, B_[j]))] for j in range(len(A))]
        for a, b in zip(rows, rows[1:]): [bm.faces.new((a[q], a[(q + 1) % 6], b[(q + 1) % 6], b[q])) for q in range(6)]
        bm.faces.new(rows[0]); bm.faces.new(rows[-1]); fin(k, bm, "canvas" if i % 2 == 0 else "canvasw", angle=50)
@prop("af_porch_light")
def porch(k):     # hangs on a wall at y = 0, middle of the glass at (0, -.75, 0); put the light there
    slab(k, [(-.24, -.45), (.24, -.45), (.24, .5), (-.24, .5)], .08, "iron", T(0, 0, .3) @ UPR, .18, .03); pipe(k, [(0, -.08, .45), (0, -.3, .78), (0, -.6, .92), (0, -.75, .78), (0, -.75, .62)], .05, "iron", sub=6)
    M = T(0, -.75, 0); turn(k, [(.01, .44), (.48, .44), (.5, .5), (.3, .62), (.1, .74), (.05, .8), (.01, .8)], "iron", M, 8, .01, 2); turn(k, [(.01, -.52), (.06, -.52), (.1, -.44), (.34, -.4), (.36, -.34), (.01, -.34)], "iron", M, 8, .01, 2)
    for i in range(8): a = math.radians(i * 45); rod(k, (.33 * math.cos(a), -.75 + .33 * math.sin(a), -.36), (.43 * math.cos(a), -.75 + .43 * math.sin(a), .46), .025, "iron", seg=8)
    turn(k, [(.01, -.33), (.29, -.33), (.385, .43), (.01, .43)], "glowmint", M, 8, .01, 2)
@prop("af_trash_can", True)
def trash(k):     # 2 across, 3.3 tall with the lid on
    rib = lambda p: p + V((p.x, p.y, 0)).normalized() * (.03 * math.cos(math.atan2(p.y, p.x) * 28) * max(0, min(1, (p.z - .46) / .2, (2.44 - p.z) / .2, (abs(p.z - 1.44) - .09) / .14)) * (p.xy.length > .8) + .03 * noise.noise(p * 1.1))
    turn(k, [(.01, .05), (.82, .05), (.84, .0), (.9, .0), (.9, .3), (.94, .34), (.9, .4), (.905, .47, 0), (.915, .68, 0), (.935, 1.19, 0), (.945, 1.34), (.985, 1.44), (.95, 1.54), (.96, 1.69, 0), (.985, 2.22, 0), (.995, 2.44, 0), (1.0, 2.5), (1.04, 2.55), (1.0, 2.62), (1.0, 2.76), (1.06, 2.8), (1.0, 2.85), (.95, 2.8), (.9, .2), (.01, .2)], "tin", segs=112, r=.02, n=2, push=rib, part="can")
    dent = lambda p: p + V((0, 0, .05 * noise.noise(p * 1.3))); turn(k, [(.01, 2.95), (1.0, 2.86), (1.02, 2.72), (1.12, 2.72), (1.12, 2.9), (1.04, 2.97), (.8, 3.05), (.76, 3.0), (.7, 3.05), (.3, 3.16), (.01, 3.18)], "zincrim", segs=64, r=.03, n=3, push=dent, part="lid")
    pipe(k, [(-.3, 0, 3.12), (-.27, 0, 3.32), (0, 0, 3.38), (.27, 0, 3.32), (.3, 0, 3.12)], .05, "zincdark", sub=5, part="lid")
    for s_ in (-1, 1): A = R("Z", 0 if s_ > 0 else 180); pipe(k, [(1.0, -.28, 2.2), (1.14, -.27, 2.2), (1.2, -.2, 2.1), (1.2, .2, 2.1), (1.14, .27, 2.2), (1.0, .28, 2.2)], .045, "zincdark", A, sub=4, part="can"); [slab(k, rect(.2, .26), .05, "zincrim", A @ T(.98, y, 2.2) @ R("Y", 90), .06, .015, "can") for y in (-.28, .28)]
    k.pivots = {"lid": {"at": [0, 1.0, 2.8], "axis": [1, 0, 0]}}
def mug_(k, r, h, body, band, fill, star_=None, sg=56):
    """origin in the middle of the base; handle to +X"""
    turn(k, [(.01, .03), (r * .78, .03), (r * .8, 0), (r * .86, 0), (r * .92, .06), (r, h * .3), (r, h * .93), (r * 1.02, h * .98), (r * .96, h), (r * .88, h * .95), (r * .86, h * .3), (.01, h * .2)], body, segs=sg, r=.03, n=4 if sg > 40 else 2)
    for z in (h * .16, h * .88): turn(k, [(r * .90 if z < h * .5 else r * .97, z - .03), (r * .965 if z < h * .5 else r + .014, z - .02), (r * .985 if z < h * .5 else r + .014, z + .02), (r * .92 if z < h * .5 else r * .97, z + .03)], band, segs=sg, r=.008, n=1)
    pipe(k, [(r * .9, 0, h * .78), (r * 1.25, 0, h * .84), (r * 1.58, 0, h * .7), (r * 1.6, 0, h * .44), (r * 1.3, 0, h * .24), (r * .9, 0, h * .22)], lambda u: .075 + .02 * abs(u - .5), body, sub=7 if sg > 40 else 4, seg=12 if sg > 40 else 8, flat=1.35); turn(k, [(.01, h * .74), (r * .9, h * .74), (r * .9, h * .8), (.01, h * .8)], fill, segs=sg, r=.005, n=1)
    if fill == "coffee": ring(k, r * .80, .025, "foam", T(0, 0, h * .8), 24, 6); [ball(k, .03 + .02 * (i % 3), "foam", T(r * .62 * math.cos(i * 2.1), r * .62 * math.sin(i * 2.1), h * .8), (1, 1, .35), 2) for i in range(7)]
    if star_: o = slab(k, star(r * .66, .52, rr=.06), .035, star_, T(0, h * .5, 0), .06, .014); wrap(o, r - .006, Matrix())
@prop("af_cup")
def cup(k): mug_(k, .36, .74, "white", "clockmint", "coffee", sg=32)
@prop("af_star_mug")
def starmug(k): mug_(k, .45, .95, "mugblue", "mugdark", "milk", "starcream")
@prop("af_alarm_clock", True)
def alarm(k):     # 1.5 tall, face to -Y, three in the morning; hands turn about Y at the face's middle
    c = .66; F = T(0, 0, c) @ UPR                                                                  # z of the clock runs to -Y
    turn(k, [(.01, -.28), (.40, -.28), (.50, -.22), (.52, -.1), (.52, .2), (.56, .24), (.55, .31), (.47, .31), (.455, .22), (.01, .22)], "clockmint", F, 64, .03, 4, part="body"); turn(k, [(.01, .2), (.46, .2), (.46, .225), (.01, .225)], "clockface", F, 56, .005, 1, part="body")
    for i in range(12): a = math.radians(i * 30); block(k, (.03 if i % 3 else .05, .07 if i % 3 else .1, .02), "ink", F @ R("Z", -i * 30) @ T(0, .40, .23), .006, "body", 1)
    for n_, a in (("12", 0), ("3", 90), ("6", 180), ("9", 270)): words(k, n_, .13, .015, "ink", F @ T(.275 * math.sin(math.radians(a)), .275 * math.cos(math.radians(a)), .232), part="body", bev=.002, res=3)
    slab(k, [(-.03, -.05), (.03, -.05), (.035, .17), (0, .25), (-.035, .17)], .02, "ink", F @ T(0, 0, .245) @ R("Z", -90), .012, .005, "hour"); slab(k, [(-.02, -.06), (.02, -.06), (.022, .3), (0, .37), (-.022, .3)], .02, "ink", F @ T(0, 0, .27), .01, .005, "minute"); turn(k, [(.01, .22), (.045, .22), (.045, .31), (.01, .315)], "chrome", F, 20, .012, part="body")
    for s_ in (-1, 1):
        pipe(k, [(s_ * .26, -.02, c - .42), (s_ * .40, -.1, .1), (s_ * .43, -.11, .05)], .04, "chrome", part="body"); ball(k, .065, "chrome", T(s_ * .43, -.11, .06), part="body"); M = T(s_ * .29, 0, c + .55) @ R("Y", s_ * 32)
        turn(k, [(.24, -.02), (.25, -.01), (.245, .05), (.19, .15), (.09, .2), (.01, .21), (.01, .18), (.08, .17), (.17, .12), (.22, .04)], "chrome", M, 40, .012, 3, part="bells"); rod(k, tuple(M @ V((0, 0, -.14))), tuple(M @ V((0, 0, .2))), .03, "steeldark", "body"); ball(k, .045, "steeldark", M @ T(0, 0, .22), (1, 1, .7), part="body")
    rod(k, (0, 0, c + .48), (0, 0, c + .72), .022, "steeldark", "hammer"); turn(k, [(.01, -.07), (.06, -.07), (.06, .07), (.01, .07)], "steeldark", T(0, 0, c + .74) @ R("Y", 90), segs=18, r=.015, part="hammer")
    pipe(k, [(-.3, .05, c + .58), (-.26, .05, c + .84), (0, .05, c + .95), (.26, .05, c + .84), (.3, .05, c + .58)], .03, "chrome", sub=6, part="body"); [turn(k, [(.01, -.36), (.07, -.36), (.07, -.27), (.01, -.27)], "chrome", F @ T(x, .05, 0), 16, .015, part="body") for x in (-.16, .16)]
    k.pivots = {"hour": {"at": [0, -.25, c], "axis": [0, 1, 0]}, "minute": {"at": [0, -.27, c], "axis": [0, 1, 0]}, "hammer": {"at": [0, 0, c + .48], "axis": [0, 1, 0]}, "bells": {"at": [0, 0, c + .6], "axis": [0, 1, 0]}}
@prop("af_slipper")
def slipper(k):   # one slipper, toe to -Y, 1.5 long, for a big bare foot; mirror in x is not needed
    sole = [(-.20, .74), (.20, .74), (.33, .5), (.29, .05), (.37, -.3), (.31, -.62), (.1, -.78), (-.12, -.78), (-.31, -.62), (-.37, -.3), (-.29, .05), (-.33, .5)]; slab(k, sole, .13, "slipdark", T(0, 0, 0), .14, .03); o = slab(k, [(x * .93, y * .96) for x, y in sole], .09, "fleece", T(0, 0, .12), .14, .035)
    def sh(u, v, d=0):                                                                            # v: 0 the toe, 1 the opening; u: 0 left, 1 right, over the foot
        y = -.79 + .80 * v ** 1.15 - d * (1 - v); q = (1 - (1 - min(1, v * 1.25)) ** 2.3) ** .5; w = (.385 - .02 * v) * q + d + .01; h = (.50 + .05 * v) * (1 - (1 - v) ** 2.6) ** .6 * 1 + d; a = math.pi * u; c_, s2 = math.cos(a), math.sin(a); return V((-w * math.copysign(abs(c_) ** .72, c_), y + .06 * (1 - s2) * v, .09 + h * s2 ** .72))
    for d, m in ((.025, "slipblue"), (-.02, "fleece")):
        bm = bmesh.new(); G = [[bm.verts.new(sh(i / 28, j / 18, d)) for i in range(29)] for j in range(19)]
        for j in range(18): [bm.faces.new((G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i])) for i in range(28)]
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); up = sum(f.normal.dot(f.calc_center_median() - V((0, -.3, .1))) for f in bm.faces) > 0
        if up != (d > 0): bmesh.ops.reverse_faces(bm, faces=bm.faces)
        o = k.finish(k._obj("p", bm), m, Matrix(), 0, 0, "X")
    pipe(k, [sh(i / 40, 1, .005) + V((0, .01, 0)) for i in range(41)], lambda u: .062 + .012 * noise.noise(V((u * 40, 0, 0))), "fleece", seg=10); pipe(k, [sh(i / 30, .70, .03) for i in range(1, 30)], .016, "slipdark", seg=6); pipe(k, [sh(i / 30, .62, .03) for i in range(1, 30)], .016, "fleece", seg=6)
@prop("af_drip")
def drip(k):      # the frozen drip on his nose: hangs from the origin, .62 long
    turn(k, [(.01, .05), (.1, .03), (.12, -.05), (.085, -.2), (.06, -.36), (.045, -.45), (.05, -.5), (.035, -.58), (.01, -.62)], "drip", segs=24, r=.05, n=5)

# ---------- OTHER (sofa, breakfast)
colours({"sofav": (P, (108, 104, 168)), "sofav2": (P, (78, 74, 130)), "cushmint": (P, (150, 212, 200)), "cushcream": (P, (232, 226, 214)), "walnut": ("Wood", (112, 92, 96)), "walnut2": ("Wood", (82, 66, 74)), "tellyteal": (P, (84, 138, 150)), "screen": (N_, (186, 255, 232)), "birch": ("Wood", (206, 194, 174)), "paint": (P, (240, 238, 230)), "seatpale": (P, (152, 182, 214)), "nickel": (M_, (200, 204, 212)),
    "crust": (P, (142, 106, 80)), "crumb": (P, (228, 208, 176)), "cardblue": (P, (96, 150, 214)), "cardnavy": (P, (40, 50, 110)), "moon": (P, (252, 240, 176)), "card": (P, (226, 218, 204)), "cereal": (P, (218, 196, 152)), "cerealpink": (P, (232, 150, 176)), "bowlw": (P, (246, 246, 248)), "blanket": (P, (100, 124, 196)), "blanketw": (P, (232, 234, 242)), "blanketd": (P, (70, 86, 150))})
@prop("af_sofa")
def af_sofa(k): LK.sofa(k); recolour(k, {"lrgreen": "sofav", "lrgreen2": "sofav2", "lrmustard": "cushcream", "lrrust": "cushmint", "lrwood2": "walnut2"})
@prop("af_telly")
def af_telly(k): LK.telly(k); recolour(k, {"lrwood": "walnut", "lrwood2": "walnut2", "lrtelly": "tellyteal", "lrscreen": "screen", "lrbrass": "nickel", "lrcream": "paint", "lrdark": "ink"})
@prop("af_table")
def af_table(k):  # round breakfast table, 3.9 across, top at 2.7
    turn(k, [(.01, 2.48), (1.7, 2.48), (1.84, 2.5), (1.95, 2.58), (1.95, 2.64), (1.88, 2.7), (.01, 2.7)], "birch", segs=72, r=.035, n=4); turn(k, [(.01, 2.3), (1.1, 2.3), (1.2, 2.38), (1.2, 2.49), (.01, 2.49)], "paint", segs=56)
    turn(k, [(.01, .3), (.24, .3), (.3, .44), (.3, .62), (.2, .74), (.17, .92), (.3, 1.2, .2), (.34, 1.5, .2), (.24, 1.78, .1), (.17, 1.9), (.23, 1.98), (.17, 2.06), (.3, 2.24, .1), (.34, 2.32), (.01, 2.32)], "paint", segs=40, r=.05, n=5)
    for i in range(4): A = R("Z", 45 + i * 90); pipe(k, [(.15, 0, .55), (.55, 0, .52), (.95, 0, .28), (1.3, 0, .1), (1.5, 0, .1)], lambda u: .15 - .05 * u, "paint", A, sub=6, seg=12, flat=.9); ball(k, .12, "paint", A @ T(1.52, 0, .11), (1.2, 1, .9))
@prop("af_chair")
def af_chair(k): LK.chair(k); recolour(k, {"lrwhite": "paint", "lrrust": "seatpale"})
@prop("af_toaster", True)
def toaster(k):   # 1.75 x 1.0 x 1.25; the slices stand up .55 when "toast" is lifted; rest position = popped
    slab(k, [(-.44, 0, .05), (.44, 0, .05), (.42, .62, .2), (.30, .98, .3), (-.30, .98, .3), (-.42, .62, .2)], 1.34, "chrome", T(-.67, 0, .12) @ R("Z", 90) @ UPR, .2, .07, "body", bn=5)
    for s_ in (-1, 1):
        slab(k, [(-.47, 0, .05), (.47, 0, .05), (.45, .62, .2), (.33, 1.02, .3), (-.33, 1.02, .3), (-.45, .62, .2)], .15, "clockmint", T(s_ * .735 - .075, 0, .10) @ R("Z", 90) @ UPR, .2, .05, "body", bn=4); [turn(k, [(.01, 0), (.09, 0), (.1, .1), (.01, .1)], "ink", T(s_ * .6, y, 0), segs=18, r=.02, part="body") for y in (-.32, .32)]
    block(k, (1.42, .84, .1), "ink", T(0, 0, .12), .03, "body")
    for i in range(3): pipe(k, [(-.55, -.455 + i * .012, .34 + i * .11), (.55, -.455 + i * .012, .34 + i * .11)], .018, "nickel", part="body", seg=8)
    for y in (-.16, .16): slab(k, rect(1.12, .2), .03, "nickel", T(0, y, 1.085), .09, .012, "body"); slab(k, rect(1.02, .13), .012, "ink", T(0, y, 1.108), .06, .004, "body")
    block(k, (.03, .07, .6), "ink", T(.815, 0, .64), .01, "body"); slab(k, rect(.34, .13), .15, "ink", T(.80, 0, .92) @ R("Y", 90) @ R("Z", 90), .05, .03, "lever"); turn(k, [(.01, 0), (.12, 0), (.1, .09), (.01, .09)], "nickel", T(.81, -.27, .38) @ R("Y", 90), segs=28, r=.02, part="body"); block(k, (.02, .02, .09), "ink", T(.905, -.27, .42), .004, "body", 1)
    pipe(k, [(-.8, .2, .2), (-1.1, .3, .05), (-1.35, .1, .045), (-1.6, .4, .045), (-1.5, .8, .045), (-1.9, 1.1, .045)], .035, "ink", sub=8, seg=8, part="body")
    sl = [(-.40, 0, .07), (.40, 0, .07), (.40, .5, .06), (.47, .64, .13), (.36, .86, .16), (0, .92, .3), (-.36, .86, .16), (-.47, .64, .13), (-.40, .5, .06)]
    for y, a in ((-.16, -2), (.16, 3)): M = T(0, y, .78) @ R("Y", a) @ UPR; slab(k, sl, .12, "crust", M @ T(0, 0, -.06), .1, .03, "toast"); [slab(k, [(x * .9, .03 + q * .93, *r) for x, q, *r in sl], .012, "crumb", M @ T(0, 0, z), .1, .004, "toast") for z in (-.066, .054)]
    k.pivots = {"toast": {"at": [0, 0, .78], "axis": [0, 0, 1]}, "lever": {"at": [.8, 0, .92], "axis": [0, 0, 1]}}
def crescent(r, cut=.5, n=18): a = [(r * math.cos(math.radians(50 + 260 * i / n)), r * math.sin(math.radians(50 + 260 * i / n)), 0) for i in range(n + 1)]; e = V(a[0][:2]); q = e.x + cut * r; R2 = math.hypot(e.x - q, e.y); t0 = math.degrees(math.atan2(-e.y, e.x - q)) % 360; b = [(q + R2 * math.cos(math.radians(t0 + (360 - 2 * t0) * i / n)), R2 * math.sin(math.radians(t0 + (360 - 2 * t0) * i / n)), 0) for i in range(1, n)]; return a + b
@prop("af_cereal_box")
def cerealbox(k): # MOON LOOPS, 1.25 x 1.85 x .5, lid open; front to -Y
    w, h, d = 1.25, 1.75, .48; block(k, (w, d, h), "cardblue", T(0, 0, h / 2), .025); f = T(0, -d / 2, 0) @ UPR
    slab(k, rect(w - .1, .62), .014, "cardnavy", f @ T(0, 1.38, 0), .05, .004); words(k, "MOON", .25, .03, "moon", f @ T(0, 1.52, .015), bev=.006, space=.95); words(k, "LOOPS", .22, .03, "white", f @ T(0, 1.22, .015), bev=.006, space=.95); slab(k, crescent(.3), .03, "moon", f @ T(-.3, .78, .002) @ R("Z", 20), .03, .01)
    slab(k, [(-.42, .22, .04), (-.30, -.14, .2), (.30, -.14, .2), (.42, .22, .04)], .03, "bowlw", f @ T(.08, .32, .004), .1, .01); slab(k, rect(.86, .07), .035, "white", f @ T(.08, .55, .004), .03, .01)
    for i, (x, y) in enumerate(((-.2, .63), (-.02, .67), (.17, .64), (.34, .63), (.07, .78), (.26, .79), (.42, .98))): ring(k, .065, .027, "cerealpink" if i % 3 == 1 else "cereal", f @ T(x, y, .03), 18, 8)
    slab(k, rect(w - .1, .09), .012, "white", f @ T(0, .09, 0), .02, .004); s_ = T(w / 2, 0, 0) @ R("Z", 90) @ UPR; slab(k, rect(d - .1, .9), .01, "white", s_ @ T(0, .7, 0), .03, .003); [slab(k, rect(d - .18 - .06 * (i % 3), .028), .008, "ink", s_ @ T(0, 1.05 - i * .085, .008), .01, .002) for i in range(9)]
    block(k, (w - .05, d - .05, .01), "ink", T(0, 0, h + .002), .002)
    for a, y in ((58, -d / 2), (-25, d / 2)): block(k, (w, .22, .016), "card", T(0, y, h) @ R("X", a) @ T(0, .11 if y < 0 else -.11, .008), .005) if y < 0 else block(k, (w, .24, .016), "cardblue", T(0, y, h) @ R("X", 65) @ T(0, .12, .008), .005)
@prop("af_bowl")
def bowl(k):      # cereal bowl with milk, loops and a spoon, 1.15 across
    turn(k, [(.01, .05), (.24, .05), (.25, 0), (.31, 0), (.33, .07), (.5, .24), (.575, .44), (.56, .47), (.53, .45), (.46, .27), (.3, .12), (.01, .1)], "bowlw", segs=56, r=.02); turn(k, [(.53, .36), (.562, .36), (.575, .41), (.55, .41)], "cardblue", segs=56, r=.004, n=1); turn(k, [(.01, .3), (.49, .3), (.50, .345), (.01, .35)], "milk", segs=40, r=.004, n=1); q = random.Random(2); L = []
    while len(L) < 21:
        a, d = q.random() * TAU, .42 * q.random() ** .6; p = V((d * math.cos(a), d * math.sin(a), .36))
        if all((p - o).length > .115 for o in L): L.append(p); ring(k, .056, .027, ("cereal", "cereal", "cerealpink")[len(L) % 3], T(*p) @ R("X", q.uniform(-25, 25)) @ R("Y", q.uniform(-25, 25)), 16, 8)
    pipe(k, [(.05, .1, .33), (.28, .24, .44), (.5, .38, .58), (.78, .55, .72)], lambda u: .032 + .018 * u, "nickel", sub=5, seg=10, flat=.5)
def cloth(size, res, start, solids, pins=None, frames=90, mass=.35, stiff=12, floor=True):
    """lets a blanket fall on boxes [(size, matrix)], gives the grid's points: (nx, ny, [V])"""
    sc = bpy.context.scene; nx, ny = round(size[0] / res), round(size[1] / res); made = []
    for s_, M in list(solids) + ([((40, 40, 2), T(0, 0, -1))] if floor else []):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=s_, verts=bm.verts); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(.1, min(s_) * .25), segments=3, affect="EDGES"); bm.transform(M); me = bpy.data.meshes.new("c"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("c", me); sc.collection.objects.link(o); m = o.modifiers.new("c", "COLLISION"); o.collision.thickness_outer = .03; o.collision.cloth_friction = 12; made.append(o)
    bm = bmesh.new(); G = [[bm.verts.new(start @ V(((i / nx - .5) * size[0], (j / ny - .5) * size[1], .004 * noise.noise(V((i * .3, j * .3, 0)))))) for i in range(nx + 1)] for j in range(ny + 1)]
    for j in range(ny): [bm.faces.new((G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i])) for i in range(nx)]
    me = bpy.data.meshes.new("cl"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("cl", me); sc.collection.objects.link(o); made.append(o); m = o.modifiers.new("cloth", "CLOTH"); c = m.settings; c.quality = 8; c.mass = mass; c.tension_stiffness = c.compression_stiffness = stiff; c.shear_stiffness = 4; c.bending_stiffness = .7; c.air_damping = 1.2; m.collision_settings.collision_quality = 4; m.collision_settings.distance_min = .035; m.collision_settings.use_self_collision = True; m.collision_settings.self_distance_min = .03; m.point_cache.frame_end = frames
    if pins:
        g = o.vertex_groups.new(name="pin"); ids = [j * (nx + 1) + i for j in range(ny + 1) for i in range(nx + 1) if pins((i / nx - .5) * size[0], (j / ny - .5) * size[1])]; g.add(ids, 1, "REPLACE"); c.vertex_group_mass = "pin"
    sc.frame_start = 1; sc.frame_end = frames
    for f in range(1, frames + 1): sc.frame_set(f)
    me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; P_ = [v.co.copy() for v in me.vertices]
    for q in made: bpy.data.objects.remove(q)
    sc.frame_set(1); return nx, ny, P_
def sheet(k, g, colour, th=.05, smooth=2):
    """the fallen cloth as a skin with a back and a hem, coloured by colour(u, v), one smooth surface across the colours"""
    nx, ny, P_ = g; I = lambda i, j: j * (nx + 1) + i
    for _ in range(smooth): Q = [p.copy() for p in P_]; [Q.__setitem__(I(i, j), P_[I(i, j)] * .5 + (P_[I(i - 1, j)] + P_[I(i + 1, j)] + P_[I(i, j - 1)] + P_[I(i, j + 1)]) * .125) for j in range(1, ny) for i in range(1, nx)]; P_ = Q
    nr = [(P_[I(min(nx, i + 1), j)] - P_[I(max(0, i - 1), j)]).cross(P_[I(i, min(ny, j + 1))] - P_[I(i, max(0, j - 1))]).normalized() for j in range(ny + 1) for i in range(nx + 1)]; F = {}
    for j in range(ny):
        for i in range(nx): c = colour((i + .5) / nx, (j + .5) / ny); a = (I(i, j), I(i + 1, j), I(i + 1, j + 1), I(i, j + 1)); F.setdefault(c, []).extend([(a, 1), (a[::-1], -1)])
    for c, L in F.items():
        V_, N, f, at = [], [], [], {}
        for a, s_ in L:
            q = []
            for v in a:
                if (v, s_) not in at: at[v, s_] = len(V_); V_.append(P_[v] + nr[v] * s_ * th / 2); N.append(nr[v] * s_)
                q.append(at[v, s_])
            f.append(q)
        me = bpy.data.meshes.new("sh"); me.from_pydata(V_, [], f); o = bpy.data.objects.new("sh", me); k.sc.collection.objects.link(o); o = k.finish(o, c, Matrix(), 0, 0, "X"); o.data.normals_split_custom_set_from_vertices(N)
    hem = [P_[I(i, 0)] for i in range(nx)] + [P_[I(nx, j)] for j in range(ny)] + [P_[I(i, ny)] for i in range(nx, 0, -1)] + [P_[I(0, j)] for j in range(ny, 0, -1)]; pipe(k, hem[::2], th * .85, "blanketd", closed=True, seg=6)
@prop("af_lap_blanket")
def lap(k):       # for s2, same origin as af_sofa: one blanket over a dad's knees (R6, middle) and a child's on each side (k .62)
    legs = [((2.0, 2.35, 1.0), T(0, -1.0, 2.55))] + [((1.25, 1.5, .62), T(s_ * 2.02, -.95, 2.36)) for s_ in (-1, 1)]; g = cloth((6.3, 3.3), .085, T(0, -1.5, 3.16), [((7.0, 2.8, 2.0), T(0, 0, 1.05))] + legs, pins=lambda x, y: y > 1.6 and abs(x) < .95, frames=80)
    sheet(k, g, lambda u, v: "blanketw" if int(u * 15) % 3 == 1 else "blanket")
@prop("af_dad_blanket")
def dadlap(k):    # for s2: over one sitting R6's legs and shoes (x -1.2 to 1.2, 1.7 to 3.1 up, to y -1.08), no sole shows, no long corner
    g = cloth((4.2, 3.2), .07, T(0, -1.15, 3.22), [((2.48, 2.5, 1.45), T(0, 0, 2.4)), ((7.0, 2.2, 1.6), T(0, .95, .92))], pins=lambda x, y: y > 1.5 and abs(x) < 1.0, frames=80)
    sheet(k, g, lambda u, v: "blanketw" if int(u * 15) % 3 == 1 else "blanket")

# ---------- HALL
colours({"bagnavy": (P, (48, 62, 128)), "bagdark": (P, (32, 40, 88)), "bagblue": (P, (120, 176, 232)), "zip": (M_, (196, 202, 216)), "heart": (P, (236, 120, 152)), "keysteel": (M_, (196, 204, 222)), "keydark": (M_, (128, 136, 160)), "rail": ("Wood", (172, 156, 150)), "rail2": ("Wood", (126, 110, 112)), "gold": (M_, (222, 212, 168))})
def heart(r, n=40): L = [(16 * math.sin(t) ** 3, 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) for t in [i / n * TAU for i in range(n)]]; return [(x * r / 17, y * r / 17, 0) for x, y in L]
@prop("af_nurse_bag")
def bag(k):       # Mom's: 2.3 wide, 1.5 high without the handles, 2.75 with; front to -Y; hang it by the handles at (0, 0, 2.6)
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=15, use_grid_fill=True); w = 4.5
    for v in bm.verts:
        p = V([math.copysign(abs(c) ** .6, c) for c in v.co]); q = (abs(p.x) ** w + abs(p.y) ** w + abs(p.z) ** w) ** (1 / w); p /= q; t = (p.z + 1) / 2; y = p.y * (.60 - .34 * t ** 1.6); x = p.x * (1.15 - .06 * t); z = .76 + p.z * .74; c_ = V((x, y, z)); c_ += V((0, p.y, 0)) * (.05 * noise.noise(c_ * 1.7) + .03 * noise.noise(c_ * 4)) * 1.3; c_.z -= .10 * (1 - p.x ** 2) * max(0, p.z); v.co = c_
    from mathutils.bvhtree import BVHTree
    BV = BVHTree.FromBMesh(bm); ty = lambda x: BV.ray_cast(V((x, 0, 5)), V((0, 0, -1)))[0].z; fin(k, bm, "bagnavy", angle=180); X = [-.84 + i * .056 for i in range(31)]
    pipe(k, [(x, 0, ty(x) + .008) for x in X], .055, "bagdark", seg=10, flat=.6); [block(k, (.032, .07, .03), "zip", T(x, 0, ty(x) + .042), .006, None, 1) for x in X[1:-1]]; [block(k, (.1, .16, .06), "bagblue", T(x, 0, ty(x) + .02), .02) for x in (X[0] - .03, X[-1] + .03)]; slab(k, rect(.09, .22), .03, "zip", T(.66, -.09, ty(.66) + .05) @ R("X", 25), .04, .01)
    cushion(k, (1.35, .26, .78), "bagdark", T(0, -.56, .58) @ R("X", -5), n=10, power=6, wrinkle=.02); cushion(k, (1.40, .30, .24), "bagblue", T(0, -.565, .93) @ R("X", -8), n=8, power=5, wrinkle=.01); ball(k, .05, "zip", T(0, -.735, .90), (1, .6, 1)); puff(k, heart(.21), .07, "heart", T(0, -.675, .55) @ R("X", -5) @ UPR)
    for s_ in (-1, 1):
        y = s_ * .30; yb = s_ * .62; pipe(k, [(-.62, yb * .98, .25), (-.62, yb * .94, .8), (-.60, y * 1.32, 1.3), (-.52, y * .8, 1.75), (-.3, y * .5, 2.45), (0, y * .42, 2.66), (.3, y * .5, 2.45), (.52, y * .8, 1.75), (.60, y * 1.32, 1.3), (.62, yb * .94, .8), (.62, yb * .98, .25)], .062, "bagblue", sub=6, seg=10, flat=1.0)
        for x in (-.61, .61): slab(k, rect(.24, .2), .04, "bagdark", T(x, s_ * .44, 1.24) @ R("X", 90 - s_ * 14 if s_ < 0 else -90 + 14), .04, .012)
    for s_ in (-1, 1): [turn(k, [(.01, 0), (.09, 0), (.09, .07), (.01, .07)], "bagdark", T(s_ * .8, y, 0), segs=16, r=.02) for y in (-.3, .3)]
    pipe(k, [(.60, -.42, 1.28), (.80, -.50, 1.12), (.84, -.58, .95)], .018, "bagblue", sub=4, seg=8); M = T(.85, -.61, .68) @ R("X", -6) @ R("Y", 6) @ UPR; slab(k, rect(.36, .5), .03, "white", M, .05, .01); slab(k, rect(.36, .12), .01, "bagblue", M @ T(0, .17, .028), .02, .003); slab(k, [(-.07, -.1, .03), (.07, -.1, .03), (.05, .0, .03), (.06, .08, .05), (-.06, .08, .05), (-.05, 0, .03)], .01, "bagnavy", M @ T(-.07, -.02, .028), .03, .003); [slab(k, rect(.28 - .08 * i, .025), .008, "ink", M @ T(-.0 - .04 * i, -.15 - .05 * i, .028), .01, .002) for i in range(2)]
@prop("af_keys")
def keys(k):      # hang from the origin: split ring, three keys, a mint star from Gus; 1.15 long
    ring(k, .17, .018, "keysteel", T(0, 0, -.17) @ UPR, 40, 8); ring(k, .17, .018, "keysteel", T(0, .03, -.17) @ UPR, 40, 8)
    for i, (a, y, m, q) in enumerate(((-22, -.03, "keysteel", 1), (4, .02, "gold", 1.1), (26, .07, "keydark", .92))):
        M = T(0, y, -.17) @ R("Y", a) @ T(0, 0, -.15) @ UPR @ Matrix.Scale(q, 4); hd = [(.16 * math.cos(math.radians(t)), -.13 + .15 * math.sin(math.radians(t)), 0) for t in range(0, 360, 20)] if i != 1 else [(-.14, -.28, .06), (.14, -.28, .06), (.16, -.06, .06), (0, .03, .05), (-.16, -.06, .06)]
        slab(k, hd, .035, m, M @ T(0, 0, -.0175), .05, .01); ring(k, .055, .012, "ink", M @ T(0, -.06, .018), 18, 6); slab(k, [(-.045, -.25, 0), (-.045, -.74, .02), (0, -.80, .02), (.045, -.74, .02), (.045, -.70, .01), (.09, -.66, .01), (.045, -.61, .01), (.10, -.55, .01), (.06, -.50, .01), (.085, -.45, .01), (.045, -.40, .01), (.045, -.25, 0)], .03, m, M @ T(0, 0, -.015), .02, .007)
    pipe(k, [(-.15, 0, -.25), (-.24, -.02, -.36), (-.27, -.03, -.48)], .016, "keysteel", sub=4, seg=8); [puff(k, soft(star(.2, .52), .05, 4, True), .055, "mint", T(-.28, 0, -.66) @ R("Y", 12) @ UPR @ (Matrix() if s_ > 0 else R("Y", 180))) for s_ in (-1, 1)]; ring(k, .03, .012, "keysteel", T(-.275, -.03, -.49) @ UPR, 14, 6)
@prop("af_hooks")
def hooks(k): LK.rail(k); recolour(k, {"lrwood": "rail", "lrwood2": "rail2", "lrbrass": "nickel"})
@prop("af_fob_watch")
def fob(k):       # pinned on Mom's front: bar at the origin, .62 long, the face upside down for everyone but her
    slab(k, rect(.34, .075), .04, "gold", T(0, 0, 0) @ UPR, .03, .012); [ring(k, .028, .009, "gold", T(0, -.02, -.055 - .05 * i) @ (UPR if i % 2 == 0 else R("Y", 90)), 14, 6) for i in range(4)]; F = T(0, .01, -.41) @ UPR; turn(k, [(.01, -.0), (.16, 0), (.19, .03), (.19, .07), (.17, .085), (.155, .07), (.01, .07)], "gold", F, 40, .015); turn(k, [(.01, .06), (.157, .06), (.157, .074), (.01, .075)], "clockface", F, 32, .004, 1)
    [block(k, (.014, .03, .01), "ink", F @ R("Z", i * 30) @ T(0, .125, .076), .002, None, 1) for i in range(12)]; block(k, (.016, .09, .01), "ink", F @ R("Z", 200) @ T(0, .04, .08), .003, None, 1); block(k, (.012, .12, .01), "ink", F @ R("Z", 80) @ T(0, .055, .084), .003, None, 1)

# ---------- LIVING, STAIRS
colours({"lampwhite": (P, (232, 236, 242)), "shadelit": (N_, (222, 240, 232)), "rugd": (P, (78, 94, 134)), "rugm": (P, (126, 146, 184)), "rugl": (P, (214, 218, 224)), "bedplum": (P, (112, 98, 130)), "bedplum2": (P, (84, 72, 102)), "bedcream": (P, (222, 214, 206)), "bone": (P, (240, 232, 212)), "peg": (P, (226, 204, 164)), "pole": ("Wood", (190, 166, 136)), "pillowa": (P, (186, 192, 222)), "pillowb": (P, (136, 206, 192)), "chalk": (P, (250, 250, 246)), "chalkdust": (P, (206, 210, 216)), "felt": (P, (66, 72, 98)), "traywood": ("Wood", (142, 112, 92))})
@prop("af_lamp")
def af_lamp(k): LK.lamp(k); recolour(k, {"lrwood2": "lampwhite", "lrbrass": "nickel", "lrshade": "shadelit", "lrrust": "lampwhite"})
@prop("af_rug")
def rug(k):       # round braided rug, 11 across, .11 thick
    L = ["rugd", "rugd", "rugm", "rugl", "rugm", "rugd", "rugd", "rugm", "rugl", "rugl", "rugm", "rugd", "rugm", "rugl", "rugd", "rugd"]; W = 5.5 / len(L); M = {c: bmesh.new() for c in set(L)}
    for i, c in enumerate(L):
        r0 = i * W; n = max(12, round(TAU * (r0 + W / 2) / .135)); n += n % 2; bm = M[c]; rows = []
        for j in range(5):
            u = j / 4; R_ = r0 + W * u
            rows.append([bm.verts.new(((R_ + .018 * math.sin(a * 3 + i)) * math.cos(a), (R_ + .018 * math.sin(a * 3 + i)) * math.sin(a), .012 + .072 * math.sin(math.pi * (.06 + .88 * u)) ** .6 + .020 * math.sin(a * n / 2 + (1 if u < .5 else -1) * 4.2 * abs(u - .5) + (math.pi if u > .5 else 0)) * math.sin(math.pi * u))) for a in [q / n * TAU for q in range(n)]])
        for a, b in zip(rows, rows[1:]): [bm.faces.new((a[q], b[q], b[(q + 1) % n], a[(q + 1) % n])) for q in range(n)]
    for c, bm in M.items():
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); up = sum(f.normal.z for f in bm.faces) > 0
        if not up: bmesh.ops.reverse_faces(bm, faces=bm.faces)
        for f in bm.faces:
            if f.normal.z < 0: f.normal_flip()
        k.finish(k._obj("p", bm), c, Matrix(), 0, 0, "X")
    ring(k, 5.5, .045, "rugl", T(0, 0, .045), 120, 8)
@prop("af_dog_bed")
def dogbed(k):    # 3.9 x 3.3, low in front; the dog lies on the cushion at .55
    f = lambda a: .46 - .17 * max(0, -math.sin(a)) ** 3; n = 72; E = lambda a, q=1.0: (1.52 * q * math.copysign(abs(math.cos(a)) ** .85, math.cos(a)), 1.25 * q * math.copysign(abs(math.sin(a)) ** .85, math.sin(a)))
    bm = bmesh.new(); rows = []
    for i in range(n):
        a = i / n * TAU; x, y = E(a); nx_ = V((x / 1.52 ** 2, y / 1.25 ** 2, 0)).normalized(); r = f(a); row = []
        for j in range(18): t = j / 18 * TAU; cr = 1 + .05 * math.sin(a * 16) * (1 if math.sin(t) > -.3 else 0) + .05 * noise.noise(V((x * 2, y * 2, t))); row.append(bm.verts.new(V((x, y, r * .92)) + nx_ * math.cos(t) * r * .95 * cr + V((0, 0, 1)) * math.sin(t) * r * .92 * cr))
        rows.append(row)
    for a, b in zip(rows, rows[1:] + rows[:1]): [bm.faces.new((a[j], a[(j + 1) % 18], b[(j + 1) % 18], b[j])) for j in range(18)]
    fin(k, bm, "bedplum", angle=180); pipe(k, [(*[c * 1.0 for c in E(i / n * TAU)], f(i / n * TAU) * 1.90) for i in range(n)], .035, "bedplum2", closed=True, seg=8)
    cushion(k, (2.7, 2.1, .5), "bedcream", T(0, 0, .34), n=16, power=3.2, sag=.1, wrinkle=.05); [ball(k, .05, "bedplum2", T(x, y, .51), (1, 1, .5)) for x in (-.55, .55) for y in (-.4, .35)]
    M = T(.75, -.35, .60) @ R("Z", 35); rod(k, tuple(M @ V((-.25, 0, 0))), tuple(M @ V((.25, 0, 0))), .065, "bone"); [ball(k, .1, "bone", M @ T(sx * .28, sy * .07, 0)) for sx in (-1, 1) for sy in (-1, 1)]
    slab(k, rect(.34, .24), .03, "bedcream", T(0, -1.60, .30) @ UPR, .04, .01)
CH = 2.95
@prop("af_fort")
def fort(k):      # what holds the blanket up: two chairs back to back, a broom pole, pegs, and cushions inside. Open side to -Y. Blanket: af_fort_blanket, same origin
    LK.chair(k); recolour(k, {"lrwhite": "paint", "lrrust": "seatpale"}); A = list(k.pieces); C_ = {}
    for o in A: C_[o.name] = o.matrix_world.copy()
    k.pieces = []; M1, M2 = T(-CH, .1, 0) @ R("Z", -90) @ T(0, -1, 0), T(CH, .1, 0) @ R("Z", 90) @ T(0, -1, 0)     # their backs hold the pole, their seats look outward
    for o in A: q = o.copy(); q.data = o.data.copy(); k.sc.collection.objects.link(q); q.matrix_world = M2 @ C_[o.name]; o.matrix_world = M1 @ C_[o.name]; k.pieces += [o, q]
    rod(k, (-CH - .7, .1, 4.02), (CH + .7, .1, 4.02), .085, "pole", seg=14); [turn(k, [(.01, -.06), (.1, -.06), (.1, .06), (.01, .06)], "pillowb", T(sx * (CH + .7), .1, 4.02) @ R("Y", 90), segs=18, r=.03) for sx in (-1, 1)]
    for x in (-2.1, -.7, .7, 2.1): M = T(x, .02, 4.14) @ R("Z", 7 * x); [slab(k, [(-.05, -.26, .03), (.05, -.26, .03), (.05, .24, .03), (-.05, .24, .03)], .05, "peg", M @ T(0, s_ * .055 + .02, 0) @ R("X", 90 + s_ * 9), .03, .012) for s_ in (-1, 1)]; ring(k, .05, .016, "chrome", M @ T(0, 0, .02) @ R("Y", 90), 16, 6)
    cushion(k, (4.6, 3.0, .42), "pillowa", T(0, .9, .22), n=16, power=5, wrinkle=.06); cushion(k, (1.7, .6, 1.25), "pillowb", T(-1.1, 1.75, .95) @ R("X", -24), power=3); cushion(k, (1.6, .6, 1.2), "blanketw", T(.9, 1.8, .92) @ R("X", -24) @ R("Y", 9), power=3)
@prop("af_fort_blanket")
def fortcloth(k): # pegged on the pole: short in front (the way in), long behind, spread on the floor
    S_ = [((.3, 1.75, .5), T(sx * (CH - .03), .1, 3.62)) for sx in (-1, 1)] + [((.22, .22, 3.6), T(sx * (CH - .1), .1 + sy * .8, 1.8)) for sx in (-1, 1) for sy in (-1, 1)] + [((2 * CH + 1, .2, .2), T(0, .1, 4.0)), ((4.4, 2.8, .4), T(0, .9, .2)), ((3.6, .8, 1.1), T(0, 1.8, .9))]
    def pin(x, y): return abs(y + .55) < .07 and any(abs(x - q) < .12 for q in (-2.1, -.7, .7, 2.1, -3.0, 3.0))
    g = cloth((6.7, 7.4), .12, T(0, .1 + .55, 4.17), S_, pins=pin, frames=110, mass=.3)
    sheet(k, g, lambda u, v: "blanketw" if int(v * 16) % 4 == 1 else "blanketd" if int(v * 16) % 4 == 3 and False else "blanket")
@prop("af_chalk")
def chalk(k):     # .62 long, lies along x, worn slanting at -x
    turn(k, [(.01, -.31), (.05, -.30), (.085, -.22), (.088, .28), (.07, .31), (.01, .31)], "chalk", R("Y", 90), 24, .015, 3, push=lambda p: p + V((.5 * (-.31 - p.z) * 0, 0, max(0, -p.z - .2) * p.x * 2.0)) + p.xy.to_3d() * .06 * noise.noise(p * 9))
@prop("af_chalk_ledge")
def ledge(k):     # the tray under the board: 6 long, wall at y = 0, sticks out to -Y; chalk, a felt wiper, dust
    block(k, (6, .5, .1), "traywood", T(0, -.25, 0), .03); block(k, (6, .07, .2), "traywood", T(0, -.48, .07), .03); block(k, (6, .08, .28), "traywood", T(0, -.04, .1), .03); q = random.Random(5)
    for x, l, a in ((-2.3, .6, 8), (-1.62, .34, -20), (-1.2, .5, 4), (.55, .22, 40), (1.9, .62, -5), (2.45, .18, 70)): turn(k, [(.01, -l / 2), (.06, -l / 2), (.082, -l / 2 + .05), (.082, l / 2 - .02), (.01, l / 2)], "chalk", T(x, -.26, .132) @ R("Z", a) @ R("Y", 90), 20, .015, 2)
    M = T(-.35, -.27, .05) @ R("Z", -6); block(k, (.85, .34, .16), "felt", M @ T(0, 0, .08), .03); block(k, (.85, .34, .13), "traywood", M @ T(0, 0, .225), .05); block(k, (.86, .36, .02), "chalkdust", M @ T(0, 0, .012), .008)
    for i in range(46): x = q.choice((-2.1, -1.3, -.3, .6, 2.0)) + q.gauss(0, .3); ball(k, q.uniform(.012, .035), "chalk" if i % 2 else "chalkdust", T(max(-2.9, min(2.9, x)), q.uniform(-.42, -.1), .055), (1.3, 1.1, .5), 1)
def mark(k, lines, w, cell=.026, seed=1, hard=.5):
    """chalk on a wall: cells along each line, kept where the chalk took; full in the middle, broken at the rims and where the hand lifted. Flat, front to -Y, just off y = 0"""
    bm = bmesh.new(); q = random.Random(seed)
    for li, L in enumerate(lines):
        L = [V(p) for p in L]; d = [0]
        for a, b in zip(L, L[1:]): d.append(d[-1] + (b - a).length)
        n = max(2, round(d[-1] / cell)); m = max(3, round(w / cell)); o = V((seed * 3.1 + li * 7.7, li * 2.3, 0)); G = []
        for i in range(n + 1):
            s_ = d[-1] * i / n; t = next(t for t in range(len(L) - 1) if d[t + 1] >= s_ - 1e-6); u = (s_ - d[t]) / (d[t + 1] - d[t]); p = L[t].lerp(L[t + 1], u); dr = (L[min(len(L) - 1, t + 1 + (u > .5 and t + 2 < len(L)))] - L[max(0, t - (u < .5 and t > 0))]).normalized(); nn = V((-dr.y, dr.x)); ww = w * (1 + .10 * noise.noise(V((s_ * 2.2, seed, li)))); G.append([(p + nn * ww * (j / m - .5), s_, j / m) for j in range(m + 1)])
        vs = {}
        def vert(i, j):
            if (i, j) not in vs: p, *_ = G[i][j]; e = cell * .3; vs[i, j] = bm.verts.new((p.x + q.uniform(-e, e), -.012, p.y + q.uniform(-e, e)))
            return vs[i, j]
        for i in range(n):
            for j in range(m):
                c = (j + .5) / m; edge = abs(c - .5) * 2; lift = max(0, 1 - min(i, n - i) / (n * .06 + 1)); g_ = noise.noise(V((i * .55, j * .9, 0)) + o) + .6 * noise.noise(V((i * .12, j * .5, 5)) + o)
                Q = (vert(i, j), vert(i, j + 1), vert(i + 1, j + 1), vert(i + 1, j))
                for z_, tr in ((0, (0, 1, 2)), (1, (0, 2, 3))):
                    if g_ + q.uniform(-.28, .28) > -.58 + hard * edge ** 3 + .5 * lift: bm.faces.new([Q[t] for t in tr])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        if f.normal.y > 0: f.normal_flip()
    return k.finish(k._obj("p", bm), "chalk", Matrix(), 0, 0, "X", smooth=False)
def tally(seed, n=5, h=1.0, gap=.22):
    q = random.Random(seed); L = []
    for i in range(min(4, n)): x = (i - 1.5) * gap + q.uniform(-.03, .03); a = q.uniform(-.05, .05); L.append([(x - a, -h / 2 + q.uniform(-.05, .05)), (x + .01, 0), (x + a, h / 2 + q.uniform(-.05, .05))])
    if n == 5: L.append([(-2.15 * gap, -h * .30 + q.uniform(-.06, .06)), (0, q.uniform(-.03, .03)), (2.15 * gap, h * .30 + q.uniform(-.06, .06))])
    return L
for i_, nm in enumerate("abcd"): MAKE["af_tally_" + nm] = lambda k, i_=i_: mark(k, tally(i_ + 3), .085, .019, i_ + 3)
MAKE["af_tally_four"] = lambda k: mark(k, tally(9, 4), .085, .019, 9); MAKE["af_stroke"] = lambda k: mark(k, [[(0, -.5), (.012, 0), (.0, .5)]], .085, .019, 12)
def arcs(cx, cz, rx, rz, a0, a1, n=20): return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + rz * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
MAKE["af_chalk_max"] = lambda k: mark(k, [[(-2.55, -1), (-2.42, 1)], [(-2.42, 1), (-1.75, -.35)], [(-1.75, -.35), (-1.12, 1.03)], [(-1.12, 1.03), (-.98, -1.02)], [(-.62, -1.03), (.08, 1.02)], [(.08, 1.02), (.78, -.97)], [(-.35, -.32), (.52, -.28)], [(1.1, 1.0), (2.45, -1.02)], [(2.5, 1.04), (1.02, -1.0)]], .2, .034, 2)
MAKE["af_chalk_gus"] = lambda k: mark(k, [arcs(-1.55, 0, .82, .98, 48, 318, 24), [(-1.5, -.12), (-.88, -.1), (-.9, -.72)], [(-.45, 1.0), (-.47, -.3)] + arcs(.12, -.3, .58, .68, 180, 360, 16) + [(.72, 1.02)], arcs(1.72, .5, .5, .48, 35, 270, 14) + arcs(1.72, -.49, .55, .5, 90, -150, 16)[1:]], .2, .034, 4)
MAKE["af_chalk_zero"] = lambda k: mark(k, [arcs(0, 0, .82, 1.2, 100, 466, 44)], .23, .034, 6)

# ---------- KITCHEN (s15 s36 s47 by night, s88 to s91 in the morning). Nothing here glows by itself: "bulb" is Neon in a dark colour, the shot paints it
colours({"range": (P, (196, 206, 200)), "ranged": (P, (150, 168, 164)), "rangetop": (P, (44, 44, 54)), "iron": (M_, (52, 52, 62)), "ovenglass": (P, (40, 36, 46)), "knob": (P, (60, 56, 66)), "enamelw": (P, (236, 232, 220)), "enamelb": (P, (44, 62, 128)), "oak": ("Wood", (164, 112, 76)), "oakd": ("Wood", (122, 80, 56)), "legpaint": (P, (112, 138, 136)), "brass": (M_, (196, 156, 88)), "shadegreen": (P, (52, 92, 88)), "bulb": (N_, (120, 96, 66)),
    "sinkw": (P, (222, 220, 212)), "sinkd": (P, (150, 148, 150)), "platew": (P, (230, 226, 214)), "plateb": (P, (110, 146, 176)), "foil": (M_, (120, 160, 214)), "biscuit": (P, (206, 156, 96)), "biscuitd": (P, (150, 100, 62)), "sugar": (P, (244, 232, 206)), "copper": (M_, (176, 112, 84))})
def dome(k, r, h, M=Matrix(), skin="shadegreen"):   # an enamel lamp shade, rim at z 0, pale inside, bulb in the middle
    turn(k, [(r, 0), (r * 1.03, .03), (r * .97, h * .22), (r * .78, h * .6, .1), (r * .4, h * .9, .1), (r * .2, h), (r * .2, h * 1.16), (.01, h * 1.16)], skin, M, 56, .03, 4); turn(k, [(r * .99, .005), (r * .93, h * .2), (r * .74, h * .56, .1), (r * .38, h * .84, .1), (.01, h * .86)], "enamelw", M, 56, .03, 4)
    ring(k, r * 1.005, .028, "brass", M @ T(0, 0, .012), 56, 8); turn(k, [(.01, h * 1.12), (r * .15, h * 1.12), (r * .15, h * 1.34), (.01, h * 1.34)], "brass", M, 24, .02); ball(k, r * .36, "bulb", M @ T(0, 0, h * .36), (1, 1, 1.12)); turn(k, [(.01, h * .5), (r * .2, h * .5), (r * .2, h * .86), (.01, h * .86)], "brass", M, 20, .01, 1)
@prop("af_pendant")
def pendant(k): dome(k, .95, .78)                    # hangs over the table; rim at the origin, the cord starts at 1.05
@prop("af_counter_lamp")
def counterlamp(k):                                  # on the wall at y = 0: a brass arm over the worktop. Shade rim at (0, -1.0, -.42)
    turn(k, [(.01, 0), (.2, 0), (.2, .05), (.12, .09), (.01, .09)], "brass", UPR, 32, .02); pipe(k, [(0, -.06, 0), (0, -.3, .03), (0, -.55, .26), (0, -.85, .34), (0, -1.0, .2), (0, -1.0, .1)], .04, "brass", sub=8, seg=10); dome(k, .46, .4, T(0, -1.0, -.42))
@prop("af_stove")
def stove(k):                                        # an old enamel range, 3.6 wide, 2.2 deep, top at 3.36 (+ .9 splash at the back), front to -Y
    block(k, (3.56, 2.1, 2.5), "range", T(0, 0, 1.75), .12, seg=5); block(k, (3.3, 1.9, .3), "iron", T(0, .05, .42), .03); [turn(k, [(.01, 0), (.1, 0), (.14, .08), (.09, .3), (.15, .5), (.01, .5)], "iron", T(x, y, 0), 20, .03) for x in (-1.5, 1.5) for y in (-.8, .8)]
    slab(k, rect(3.68, 2.24), .2, "rangetop", T(0, 0, 3.14), .14, .05); slab(k, rect(3.66, .9), .12, "range", T(0, 1.1, 3.76) @ UPR, .2, .04); pipe(k, [(-1.7, -1.2, 3.02), (1.7, -1.2, 3.02)], .045, "nickel"); [rod(k, (x, -1.0, 3.02), (x, -1.2, 3.02), .035, "nickel") for x in (-1.5, 1.5)]
    for x in (-.85, .85):
        for y in (-.5, .5):
            turn(k, [(.01, 0), (.36, 0), (.4, .03), (.36, .06), (.01, .05)], "iron", T(x, y, 3.335), 36, .01, 1); turn(k, [(.01, 0), (.17, 0), (.2, .05), (.12, .09), (.01, .09)], "nickel", T(x, y, 3.36), 28, .02, 2); ring(k, .5, .03, "iron", T(x, y, 3.47), 40, 8)
            for a in range(4): M = T(x, y, 3.47) @ R("Z", 45 + a * 90); rod(k, tuple(M @ V((.2, 0, 0))), tuple(M @ V((.5, 0, 0))), .03, "iron"); rod(k, tuple(M @ V((.5, 0, 0))), tuple(M @ V((.5, 0, -.13))), .03, "iron")
    f = T(0, -1.05, 0) @ UPR
    slab(k, rect(3.3, .42), .05, "ranged", f @ T(0, 2.68, 0), .08, .015); [(turn(k, [(.01, 0), (.15, 0), (.16, .04), (.12, .15), (.01, .16)], "knob", f @ T(x, 2.68, .045), 32, .02), block(k, (.025, .11, .02), "enamelw", f @ T(x, 2.72, .205), .004, None, 1)) for x in (-1.35, -.95, .95, 1.35)]; turn(k, [(.01, 0), (.17, 0), (.18, .05), (.01, .06)], "brass", f @ T(0, 2.68, .04), 40, .015); turn(k, [(.01, .06), (.14, .06), (.14, .072), (.01, .072)], "enamelw", f @ T(0, 2.68, .04), 40, .003, 1); block(k, (.02, .1, .01), "ink", f @ T(.02, 2.71, .118), .002, None, 1)
    slab(k, rect(2.1, 1.62), .1, "range", f @ T(-.58, 1.5, .0), .12, .03); slab(k, rect(1.46, .78), .03, "nickel", f @ T(-.58, 1.4, .09), .12, .012); slab(k, rect(1.34, .66), .03, "ovenglass", f @ T(-.58, 1.4, .1), .09, .008); pipe(k, [(-1.4, -1.33, 2.12), (.24, -1.33, 2.12)], .055, "nickel"); [rod(k, (x, -1.1, 2.12), (x, -1.33, 2.12), .04, "nickel") for x in (-1.3, .14)]
    for z, h in ((1.94, .74), (1.1, .82)): slab(k, rect(1.02, h), .1, "range", f @ T(1.1, z, .0), .1, .03); pipe(k, [(.8, -1.28, z + h * .3), (1.4, -1.28, z + h * .3)], .04, "nickel"); [rod(k, (x, -1.1, z + h * .3), (x, -1.28, z + h * .3), .03, "nickel") for x in (.86, 1.34)]
@prop("af_hood")
def hood(k):                                         # over the range: 3.7 x 2.3 at its lip (z 0), up to a pipe at z 1.6; wall at y 1.1; a rail with a ladle, a whisk and a slotted spoon
    bm = bmesh.new(); L = []
    for w, d, y, z in ((1.85, 1.15, 0, .22), (1.5, .95, .15, .6), (.95, .68, .42, 1.1), (.62, .55, .55, 1.6)): L.append([bm.verts.new((a * w, y + b * d, z)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for a, b in zip(L, L[1:]): [bm.faces.new((a[i], a[(i + 1) % 4], b[(i + 1) % 4], b[i])) for i in range(4)]
    bm.faces.new(L[0][::-1]); bm.faces.new(L[-1]); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > .1], offset=.05, segments=3, affect="EDGES"); fin(k, bm, "range", angle=30); slab(k, rect(3.78, 2.38), .26, "ranged", T(0, 0, 0), .1, .04); pipe(k, [(-1.7, -1.26, .02), (1.7, -1.26, .02)], .035, "brass"); [rod(k, (x, -1.17, .1), (x, -1.26, .02), .03, "brass") for x in (-1.6, 0, 1.6)]
    for x, kind in ((-1.1, 0), (-.5, 1), (.9, 2)):
        ring(k, .06, .016, "nickel", T(x, -1.27, -.06) @ R("Y", 90), 20, 6); rod(k, (x, -1.27, -.1), (x, -1.27, -.95), .03, "oakd" if kind == 2 else "nickel")
        if kind == 0: ball(k, .2, "nickel", T(x, -1.32, -1.06), (1, 1, .75))
        elif kind == 1: [pipe(k, [(x, -1.27, -.9), (x + .13 * math.cos(a), -1.27 + .13 * math.sin(a), -1.15), (x + .1 * math.cos(a), -1.27 + .1 * math.sin(a), -1.36), (x, -1.27, -1.44)], .011, "nickel", sub=5, seg=6) for a in [i * TAU / 8 for i in range(8)]]
        else: slab(k, [(-.13, -.2, .1), (.13, -.2, .1), (.1, .2, .08), (-.1, .2, .08)], .04, "oakd", T(x, -1.25, -1.1) @ UPR, .08, .012)
@prop("af_milk_pan")
def milkpan(k):                                      # enamel, cream with a blue rim, 1.24 across, a lip to pour from, its handle to -X; milk at .42
    lip = lambda q: q + V((0, -.09 * max(0, (q.z - .4) / .2) ** 1.5 * max(0, -q.y / .6) ** 10, 0)) if q.y < 0 else q
    turn(k, [(.01, 0), (.5, 0), (.57, .07, .06), (.6, .3), (.62, .58), (.6, .6), (.57, .57), (.55, .3), (.52, .09), (.01, .06)], "enamelw", segs=64, push=lip); turn(k, [(.575, .572), (.622, .565), (.645, .59), (.625, .622), (.585, .615)], "enamelb", segs=64, r=.01, n=2, push=lip); turn(k, [(.01, .36), (.55, .36), (.556, .42), (.01, .425)], "milk", segs=56, r=.004, n=1); ring(k, .53, .018, "foam", T(0, 0, .42), 48, 6); [ball(k, .035 + .015 * (i % 3), "foam", T(.47 * math.cos(i * .9 + 1), .47 * math.sin(i * .9 + 1), .42), (1, 1, .4), 2) for i in range(6)]
    pipe(k, [(-.58, 0, .47), (-.78, 0, .53), (-1.2, 0, .6), (-1.66, 0, .62)], lambda u: .062 + .03 * u, "enamelb", sub=6, seg=12, flat=.6); ring(k, .05, .016, "nickel", T(-1.6, 0, .62), 18, 6)
@prop("af_milk_bottle")
def milkbottle(k):                                   # a pint of milk from the doorstep, 1.5 tall, one glass left out of it
    turn(k, [(.01, 0), (.28, 0), (.32, .05), (.32, .78), (.28, 1.0, .1), (.17, 1.2, .1), (.165, 1.34), (.01, 1.34)], "milk", segs=48); turn(k, [(.165, 1.3), (.2, 1.33), (.2, 1.4), (.165, 1.42)], "sinkw", segs=40, r=.012, n=2); turn(k, [(.01, 1.4), (.2, 1.4), (.215, 1.44), (.19, 1.5), (.01, 1.5)], "foil", segs=40, r=.012, n=2); turn(k, [(.31, .28), (.328, .28), (.328, .66), (.31, .66)], "plateb", segs=48, r=.004, n=1); o = slab(k, star(.15, .52, rr=.02), .03, "starcream", T(0, .47, 0), .02, .01); wrap(o, .322, Matrix())
@prop("af_cookie_plate")
def cookieplate(k):                                  # star biscuits on a saucer, one bitten
    turn(k, [(.01, .05), (.3, .05), (.32, 0), (.4, 0), (.42, .05), (.7, .13), (.72, .16), (.69, .17), (.42, .09), (.01, .08)], "platew", segs=56, r=.02); turn(k, [(.63, .142), (.665, .152), (.66, .165), (.625, .155)], "plateb", segs=56, r=.003, n=1)
    for i, (x, y, z, a, t) in enumerate(((-.2, .06, .1, 10, 0), (.2, .16, .1, 50, 0), (.06, -.16, .17, -20, 16))): M = T(x, y, z) @ R("Z", a) @ R("X", t); slab(k, star(.3, .56, rr=.06), .09, "biscuit", M, .07, .03); [ball(k, .022, "sugar", M @ T(.16 * math.cos(q * 2.4), .16 * math.sin(q * 2.4), .09), (1, 1, .6), 1) for q in range(7)]
@prop("af_kitchen_table")
def ktable(k):                                       # 4.8 x 2.4, top at 3.0: four thick boards, a painted frame with a drawer, turned legs
    for i in range(4): slab(k, rect(4.8, .585), .2, "oak" if i % 2 else "oakd", T(0, -.9 + i * .6, 2.8), .05, .03)
    for y in (-.98, .98): block(k, (4.1, .12, .42), "legpaint", T(0, y, 2.58), .02)
    for x in (-2.08, 2.08): block(k, (.12, 1.9, .42), "legpaint", T(x, 0, 2.58), .02)
    slab(k, rect(1.3, .3), .05, "legpaint", T(0, -1.04, 2.58) @ UPR, .04, .015); ball(k, .07, "brass", T(0, -1.14, 2.58))
    for x in (-2.1, 2.1):
        for y in (-1.0, 1.0): block(k, (.3, .3, .62), "legpaint", T(x, y, 2.49), .03); turn(k, [(.01, 0), (.1, 0), (.13, .1), (.1, .24), (.12, .4), (.15, 1.5, .2), (.1, 1.78), (.15, 1.86), (.1, 1.94), (.15, 2.06), (.15, 2.2), (.01, 2.2)], "legpaint", T(x, y, 0), 28, .04, 3)
@prop("af_kitchen_stool")
def kstool(k):                                       # seat top at 2.7, 1.36 across, a step for short legs
    turn(k, [(.01, 2.5), (.6, 2.5), (.68, 2.58), (.67, 2.68), (.55, 2.7), (.01, 2.67)], "oak", segs=56, r=.04); L = [V((.62 * math.cos(a), .62 * math.sin(a), 0)) for a in [math.radians(45 + i * 90) for i in range(4)]]
    for p in L: pipe(k, [tuple(p), tuple(p * .82 + V((0, 0, 1.2))), tuple(p * .62 + V((0, 0, 2.52)))], lambda u: .075 + .025 * math.sin(u * math.pi), "legpaint")
    for z, q in ((.8, .88), (1.5, .78)): [rod(k, tuple(L[i] * q + V((0, 0, z + .12 * (i % 2)))), tuple(L[(i + 1) % 4] * q + V((0, 0, z + .12 * (i % 2)))), .045, "legpaint") for i in range(4)]
@prop("af_sink")
def sink(k):                                         # a deep white sink with a brass swan-neck tap; worktop level at z 0, 2.7 wide, 1.9 deep, its front to -Y
    for s, M in (((2.7, .16, 1.05), T(0, -.87, -.47)), ((2.7, .16, 1.05), T(0, .87, -.47)), ((.16, 1.6, 1.05), T(-1.27, 0, -.47)), ((.16, 1.6, 1.05), T(1.27, 0, -.47))): block(k, s, "sinkw", M, .05)
    block(k, (2.5, 1.7, .12), "sinkd", T(0, 0, -.9), .02); turn(k, [(.01, 0), (.34, 0), (.34, .06), (.12, .1), (.12, .22), (.01, .22)], "brass", T(0, .9, .05), 32, .02); pipe(k, [(0, .9, .2), (0, .9, 1.0), (0, .8, 1.36), (0, .5, 1.5), (0, .18, 1.34), (0, .1, 1.05)], .065, "brass", sub=8, seg=14); turn(k, [(.01, 0), (.09, 0), (.09, .1), (.01, .1)], "brass", T(0, .1, .97), 20, .01)
    for x in (-.5, .5): turn(k, [(.01, 0), (.12, 0), (.07, .08), (.07, .26), (.01, .28)], "brass", T(x, .9, .05), 24, .015); [(rod(k, tuple(T(x, .9, .32) @ R("Z", a + 20) @ V((-.2, 0, 0))), tuple(T(x, .9, .32) @ R("Z", a + 20) @ V((.2, 0, 0))), .03, "brass")) for a in (0, 90)]; ball(k, .055, "enamelw", T(x, .9, .36))
@prop("af_dish_rack")
def dishrack(k):                                     # 1.9 x 1.0: supper's plates and a cup, washed
    for y in (-.42, .42): rod(k, (-.95, y, .1), (.95, y, .1), .035, "oak"); rod(k, (-.95, y, .62), (.95, y, .62), .035, "oak"); [rod(k, (-.8 + i * .2, y, .1), (-.8 + i * .2, y, .62), .022, "oak", seg=8) for i in range(9)]
    for x in (-.95, .95): rod(k, (x, -.5, .1), (x, .5, .1), .05, "oakd"); rod(k, (x, -.42, 0), (x, -.42, .7), .045, "oakd"); rod(k, (x, .42, 0), (x, .42, .7), .045, "oakd")
    for i, x in enumerate((-.7, -.5, -.3, -.1)): M = T(x, 0, .72) @ R("Y", 84); d = .62 - .05 * (i % 2); turn(k, [(.01, 0), (d * .6, 0), (d, .09), (d, .12), (d * .6, .04), (.01, .04)], "platew" if i % 2 else "plateb", M, 48, .012, 2)
    turn(k, [(.01, .62), (.22, .62), (.26, .58), (.3, .14), (.27, .14), (.2, .56), (.01, .57)], "enamelw", T(.5, 0, .05), 36, .02); ring(k, .14, .035, "enamelw", T(.84, 0, .42) @ UPR, 24, 8)
@prop("af_kettle")
def kettle(k):                                       # 1.3 tall with its handle, spout to +X
    turn(k, [(.01, 0), (.5, 0), (.58, .06), (.56, .34, .2), (.38, .66, .14), (.24, .74), (.01, .74)], "enamelb", segs=56); turn(k, [(.01, .73), (.25, .73), (.23, .8), (.1, .86), (.01, .86)], "enamelb", segs=40); ball(k, .07, "brass", T(0, 0, .93)); pipe(k, [(.46, 0, .24), (.72, 0, .36), (.82, 0, .6), (.96, 0, .74)], lambda u: .13 - .065 * u, "enamelb", sub=7, seg=14); pipe(k, [(-.34, 0, .62), (-.42, 0, 1.0), (-.2, 0, 1.24), (.2, 0, 1.24), (.42, 0, 1.0), (.34, 0, .62)], .045, "oakd", sub=7, seg=10)

# ---------- BEDROOM, LOST porch and gate (s19 to s22)
colours({"fwood": ("Wood", (150, 104, 72)), "fwood2": ("Wood", (104, 68, 50)), "fmat": (P, (232, 222, 204)), "qblue": (P, (84, 104, 158)), "qdeep": (P, (54, 66, 118)), "qcream": (P, (232, 220, 196)), "qrose": (P, (196, 118, 122)), "bwood": ("Wood", (146, 96, 68)), "bwood2": ("Wood", (112, 72, 54)), "bshade": (P, (226, 176, 96)), "bbrass": (M_, (196, 154, 84)), "bear": (P, (158, 108, 76)), "bear2": (P, (214, 176, 136)), "bearink": (P, (34, 24, 28)), "bearbow": (P, (70, 96, 170)), "comica": (P, (92, 150, 190)), "comicb": (P, (196, 92, 104)), "comicc": (P, (228, 204, 120)), "paper": (P, (236, 228, 212)), "ballw": (P, (242, 238, 230)), "ballk": (P, (44, 36, 46)), "ballseam": (P, (150, 142, 144)), "rock": ("Wood", (142, 96, 74)), "rock2": ("Wood", (108, 70, 58)), "wool": (P, (206, 96, 120)), "wool2": (P, (226, 130, 148)), "needle": (M_, (206, 200, 196)), "wicker": ("Wood", (170, 128, 88)), "wicker2": ("Wood", (134, 96, 66))})
@prop("af_frame")
def pframe(k):                                       # a picture frame, 1.56 wide, 1.9 high, .16 deep, back at y = 0, middle at the origin; opening 1.2 x 1.54, mat 1.04 x 1.38 inside
    def rim(w, h, t, d, mat, y=0, b=.01):            # four mitred sides
        for a, L, S in ((0, w, h), (90, h, w), (180, w, h), (270, h, w)):
            M = T(0, y, 0) @ R("Y", a) @ T(0, 0, S / 2); slab(k, [(-L / 2, 0), (L / 2, 0), (L / 2 - t, -t), (-L / 2 + t, -t)], d, mat, M @ UPR, .004, b)
    rim(1.56, 1.9, .1, .12, "fwood2"); rim(1.44, 1.78, .12, .17, "fwood", b=.012); rim(1.22, 1.56, .09, .07, "fmat", b=.006)
@prop("af_gus_quilt")
def gquilt(k):                                       # lies on lr_bed at .92 (same origin): pushed down from the pillow, over two short legs, hanging at both sides
    g = cloth((6.0, 4.6), .075, T(-.1, -1.42, 3.2) @ R("X", -3), [((4.06, 7.4, 2.1), T(0, 0, 1.03)), ((.62, 2.1, .74), T(-.58, -.08, 2.38)), ((.62, 2.1, .74), T(0, -.08, 2.38)), ((4.4, .2, 2.7), T(0, -3.78, 1.35))], frames=110, mass=.5, stiff=9)
    def col(u, v):
        a, b = u * 10, v * 8; i, j = int(a), int(b); x, y = a % 1 - .5, b % 1 - .5; d = abs(x) + abs(y)
        if max(abs(x), abs(y)) > .44: return "qdeep"
        return ("qcream" if d < .36 else "qblue") if (i + j) % 2 else ("qrose" if d < .2 else "qcream" if d < .42 else "qblue")
    sheet(k, g, col, .09, 2)
@prop("af_night_table")
def ntable(k):                                       # 1.5 x 1.4, top at 2.1, a drawer and an open shelf with two books
    slab(k, rect(1.6, 1.5), .13, "bwood", T(0, 0, 1.97), .05, .035)
    for x in (-.66, .66):
        for y in (-.6, .6): turn(k, [(.01, 0), (.07, 0), (.1, .12), (.08, .3), (.1, 1.1), (.1, 1.97), (.01, 1.97)], "bwood2", T(x, y, 0), 20, .03)
    block(k, (1.3, 1.2, .5), "bwood2", T(0, 0, 1.7), .03); slab(k, rect(1.1, .36), .05, "bwood", T(0, -.6, 1.7) @ UPR, .03, .015); ball(k, .07, "bbrass", T(0, -.7, 1.7)); slab(k, rect(1.34, 1.24), .08, "bwood", T(0, 0, .5), .03, .02)
    for i, (c, w) in enumerate((("qblue", .95), ("qrose", .8))): block(k, (w, .72, .15), c, T(.04 * i, 0, .66 + i * .16) @ R("Z", 7 - 16 * i), .03)
@prop("af_bed_lamp")
def blamp(k):                                        # 1.75 tall, a pleated shade on a turned brass foot; the light sits at 1.2
    turn(k, [(.01, 0), (.34, 0), (.36, .05), (.3, .1), (.1, .15), (.07, .24), (.15, .42), (.17, .55), (.07, .72), (.05, .95), (.01, .95)], "bbrass", segs=40, r=.03)
    n = 44; bm = bmesh.new(); rows = [[bm.verts.new(((r + (.018 if i % 2 else -.006)) * math.cos(TAU * i / n), (r + (.018 if i % 2 else -.006)) * math.sin(TAU * i / n), z)) for i in range(n)] for r, z in ((.6, .82), (.36, 1.72), (.34, 1.72), (.58, .82))]
    for a, b in zip(rows, rows[1:] + rows[:1]): [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]
    fin(k, bm, "bshade", Matrix(), 20); ring(k, .605, .025, "bbrass", T(0, 0, .82), 44, 6); ring(k, .36, .02, "bbrass", T(0, 0, 1.72), 44, 6)
@prop("af_bear")
def bear(k):                                         # a worn plush bear sitting, 1.55 tall, a bow, a patch on its belly
    ball(k, .46, "bear", T(0, 0, .46), (1, .9, 1.06)); ball(k, .36, "bear2", T(0, -.14, .44), (.86, .84, .98)); ball(k, .4, "bear", T(0, -.05, 1.14), (1.06, .94, .92)); ball(k, .19, "bear2", T(0, -.38, 1.05), (1.1, .8, .8)); ball(k, .06, "bearink", T(0, -.53, 1.11), (1.3, .7, .9))
    for s in (-1, 1): ball(k, .15, "bear", T(s * .3, -.02, 1.46), (1, .55, 1)); ball(k, .09, "bear2", T(s * .3, -.09, 1.46), (1, .4, 1)); ball(k, .048, "bearink", T(s * .15, -.39, 1.2)); pipe(k, [(s * .34, -.05, .78), (s * .54, -.16, .55), (s * .56, -.3, .34)], lambda u: .15 - .02 * math.cos(u * 6), "bear", sub=6, seg=16); ball(k, .15, "bear", T(s * .56, -.31, .33)); pipe(k, [(s * .2, -.1, .2), (s * .34, -.45, .17), (s * .4, -.72, .18)], .17, "bear", sub=6, seg=16); ball(k, .19, "bear", T(s * .41, -.74, .2), (.95, .6, 1.1)); ball(k, .11, "bear2", T(s * .415, -.83, .2), (1, .35, 1.1)); ball(k, .13, "bearbow", T(s * .15, -.36, .82), (1.25, .45, .8))
    ball(k, .06, "bearbow", T(0, -.4, .82)); ring(k, .27, .045, "bearbow", T(0, -.05, .83), 30, 8)
@prop("af_comics")
def comics(k):                                       # a slipped pile and one left open, face down; 2.4 across
    for i, (c, a, x) in enumerate((("comica", 8, 0), ("comicb", -14, .06), ("comicc", 21, -.04), ("comica", -4, .08), ("comicb", 33, .1))): M = T(-.5 + x, .1 * (i % 2), i * .06) @ R("Z", a); slab(k, rect(.92, 1.3), .035, "paper", M, .01, .008); slab(k, rect(.95, 1.33), .02, c, M @ T(0, 0, .035), .01, .006); slab(k, rect(.6, .24), .006, "paper", M @ T(0, .42, .055), .02, .002); slab(k, star(.24, .5, rr=.02), .006, "comicc" if c != "comicc" else "comicb", M @ T(0, -.16, .055), .01, .002)
    for s in (-1, 1): M = T(.75, -.1, .2) @ R("Z", 24) @ T(s * .4, 0, -.08) @ R("Y", s * 21); slab(k, rect(.88, 1.24), .03, "paper", M, .01, .008); slab(k, rect(.9, 1.26), .018, "comicb", M @ T(0, 0, .03), .01, .005); slab(k, rect(.62, .5), .006, "comicc", M @ T(0, .25, .048), .02, .002)
@prop("af_football")
def football(k):                                     # 1 across, black and white leather with sunk seams
    import itertools; g = (1 + 5 ** .5) / 2; ico = [V(p).normalized() for p in [(0, a, b * g) for a in (-1, 1) for b in (-1, 1)] + [(a, b * g, 0) for a in (-1, 1) for b in (-1, 1)] + [(b * g, 0, a) for a in (-1, 1) for b in (-1, 1)]]
    e = min((a - b).length for a, b in itertools.combinations(ico, 2)); tri = [t for t in itertools.combinations(range(12), 3) if all(abs((ico[a] - ico[b]).length - e) < .01 for a, b in itertools.combinations(t, 2))]
    def patch(pts, mat):
        c = sum(pts, V()) / len(pts); n = c.normalized(); u = (pts[0] - c).normalized(); w = n.cross(u); pts = sorted(pts, key=lambda p: math.atan2((p - c).dot(w), (p - c).dot(u))); bm = bmesh.new(); rows = []
        for s_ in (1.0, .955, .9, .75, .5, .25):
            row = []
            for i in range(len(pts)):
                for j in range(5): p = pts[i].lerp(pts[(i + 1) % len(pts)], j / 5); q = (c + (p - c) * s_).normalized(); row.append(bm.verts.new(q * (.484 if s_ == 1 else .496 if s_ > .95 else .5)))
            rows.append(row)
        m = bm.verts.new(n * .5); N = len(rows[0]); [bm.faces.new((a[i], a[(i + 1) % N], b[(i + 1) % N], b[i])) for a, b in zip(rows, rows[1:]) for i in range(N)]; [bm.faces.new((rows[-1][i], rows[-1][(i + 1) % N], m)) for i in range(N)]; fin(k, bm, mat, Matrix(), 60)
    for i in range(12): patch([ico[i].lerp(ico[j], 1 / 3) for j in range(12) if j != i and abs((ico[i] - ico[j]).length - e) < .01], "ballk")
    for t in tri: patch([ico[a].lerp(ico[b], 1 / 3) for a in t for b in t if a != b], "ballw")
    ball(k, .485, "ballseam")
@prop("af_rocker")
def rocker(k):                                       # Grandma's rocking chair: seat at 2.1, 2.3 wide, 5.3 tall, front to -Y; the ground line at z 0 under the middle of the runners
    for s in (-1, 1):
        x = s * .98; pipe(k, [(x, -1.75, .42), (x, -1.2, .16), (x, -.4, .08), (x, .5, .1), (x, 1.3, .26), (x, 2.0, .58)], .1, "rock2", sub=7, seg=10, flat=.9)
        turn(k, [(.01, 0), (.1, 0), (.15, .3), (.1, .5), (.14, 1.0), (.1, 1.3), (.13, 2.9), (.01, 2.9)], "rock", T(x, -.85, .14), 22, .04); rod(k, (x, .85, .2), (x * .98, 1.0, 2.1), .11, "rock"); pipe(k, [(x * .98, .95, 2.0), (x, 1.15, 3.4), (x, 1.5, 5.1)], lambda u: .11 - .025 * u, "rock", sub=6, seg=12); ball(k, .13, "rock", T(x, 1.52, 5.18))
        slab(k, [(-.2, -1.15), (.2, -1.15), (.15, 1.25), (-.15, 1.25)], .12, "rock", T(x, 0, 3.0), .1, .04); rod(k, (x, -.85, .95), (x, .9, .95), .06, "rock2")
    slab(k, [(-1.15, -1.1), (1.15, -1.1), (1.0, 1.1), (-1.0, 1.1)], .16, "rock", T(0, 0, 2.0), .16, .06); ball(k, 1, "wool2", T(0, -.05, 2.25), (.92, .88, .17)); rod(k, (-.98, -.85, 1.15), (.98, -.85, 1.15), .07, "rock2")
    for i in range(7): x = -.72 + i * .24; pipe(k, [(x, 1.0, 2.1), (x, 1.2, 3.4), (x, 1.44, 4.6)], .042, "rock2", sub=4, seg=8)
    slab(k, [(-1.05, -.3), (1.05, -.3), (1.0, .22), (.5, .42), (-.5, .42), (-1.0, .22)], .12, "rock", T(0, 1.5, 4.75) @ R("X", 76), .12, .04)
@prop("af_wool")
def wool(k):                                         # a ball of wool .9 across: thread wound in six directions
    ball(k, .4, "wool", Matrix()); q = random.Random(4)
    for i in range(9):
        M = R("X", q.uniform(0, 180)) @ R("Y", q.uniform(0, 180))
        for j in range(-3, 4): z = j * .075; ring(k, (.425 ** 2 - z * z) ** .5, .036, "wool2" if (i + j) % 3 == 0 else "wool", M @ T(0, 0, z), 30, 6)
@prop("af_wool_basket")
def wbasket(k):                                      # 1.7 across, .95 high, woven; three balls and the scarf on its needles
    for z in range(9): ring(k, .62 + .024 * z, .062, "wicker" if z % 2 else "wicker2", T(0, 0, .07 + z * .1), 40, 8)
    for i in range(20): a = TAU * i / 20; rod(k, (.62 * math.cos(a), .62 * math.sin(a), 0), (.84 * math.cos(a), .84 * math.sin(a), .93), .03, "wicker2", seg=6)
    turn(k, [(.01, 0), (.62, 0), (.62, .06), (.01, .06)], "wicker2"); ring(k, .84, .075, "wicker", T(0, 0, .95), 44, 8); pipe(k, [(-.84, 0, .95), (-.7, 0, 1.6), (0, 0, 1.95), (.7, 0, 1.6), (.84, 0, .95)], .06, "wicker", sub=7)
    for x, y, c in ((-.32, -.1, "wool"), (.3, .2, "qcream"), (.18, -.36, "qblue")): ball(k, .36, c, T(x, y, .82)); [ring(k, .36, .03, c, T(x, y, .82) @ R("X", i * 37) @ R("Y", i * 61), 26, 6) for i in range(6)]
    for s in (-1, 1): rod(k, (s * .5, .1, 1.5), (-s * .1, -.15, .8), .025, "needle"); ball(k, .05, "needle", T(s * .5, .1, 1.5))

# ---------- SCHOOL, BATH, LAKE, MAX (s25 to s31). No orange here either: the badge is the only one
colours({"lock": (P, (128, 172, 208)), "lockd": (P, (92, 134, 174)), "lockin": (P, (52, 74, 104)), "zsteel": (M_, (186, 194, 206)), "steeld": (M_, (92, 98, 112)), "zplate": (P, (244, 246, 248)), "bookr": (P, (176, 62, 78)), "bookg": (P, (70, 132, 112)), "booky": (P, (232, 200, 104)), "jacket": (P, (96, 72, 132)), "pail": (P, (236, 206, 72)), "paild": (P, (196, 160, 46)), "moppy": (P, (222, 220, 210)), "mopd": (P, (176, 176, 172)), "greyw": (P, (126, 140, 146)), "rubberk": (P, (40, 42, 52)), "ashpole": ("Wood", (196, 160, 116)),
    "bannerb": (P, (62, 98, 178)), "bannerl": (P, (40, 68, 138)), "zcream": (P, (250, 244, 226)), "rope": (P, (206, 186, 150)), "doorb": (P, (74, 116, 160)), "doord": (P, (50, 84, 124)), "paneglow": (N_, (206, 230, 246)), "frameW": (P, (238, 240, 242)), "framed": (P, (198, 206, 214)), "cork": (P, (188, 146, 104)), "oakf": ("Wood", (150, 106, 74)), "note1": (P, (250, 246, 232)), "note2": (P, (252, 226, 120)), "note3": (P, (160, 210, 236)), "note4": (P, (244, 170, 186)), "pinr": (P, (206, 48, 66)), "tongue": (P, (226, 104, 118)), "rad": (P, (226, 230, 232)),
    "porc": (P, (248, 250, 252)), "porcin": (P, (226, 236, 242)), "claw": (M_, (206, 184, 128)), "foamw": (P, (252, 253, 255)), "foamb": (P, (214, 232, 248)), "bubble": (P, (232, 244, 255)), "duckyel": (P, (252, 218, 62)), "duckbill": (P, (222, 82, 96)), "sponge": (P, (246, 206, 120)), "sponged": (P, (206, 158, 78)), "soap": (P, (236, 170, 196)), "bottle": (P, (96, 186, 176)),
    "deck": ("Wood", (150, 116, 90)), "deckd": ("Wood", (112, 84, 68)), "railw": ("Wood", (168, 128, 96)), "ironk": (M_, (62, 62, 74)), "reed": (P, (112, 138, 72)), "reedd": (P, (76, 104, 62)), "cattail": (P, (104, 66, 46)), "rocka": ("Slate", (142, 140, 146)), "rockb": ("Slate", (108, 108, 118)), "moss": (P, (98, 122, 66)), "mbody": (P, (172, 160, 148)), "mback": (P, (112, 92, 78)), "mhead": (P, (28, 104, 76)), "mring": (P, (246, 246, 240)), "mbreast": (P, (112, 62, 46)), "mbill": (P, (214, 190, 78)), "mtail": (P, (44, 44, 56)),
    "leafr": (P, (176, 36, 46)), "leafv": (P, (122, 20, 36)), "wool1": (P, (48, 82, 146)), "zwool2": (P, (78, 116, 184)), "wool3": (P, (28, 50, 98)), "packg": (P, (74, 110, 96)), "packd": (P, (48, 76, 68)), "packt": (P, (202, 168, 116)), "cord": (P, (236, 238, 244)), "bedcord": (P, (122, 94, 160)), "bedcordd": (P, (84, 62, 118)), "bedfleece": (P, (240, 228, 206)), "bedfleeced": (P, (214, 196, 170))})
def se(a, rx, ry, p=4): c, s = math.cos(a), math.sin(a); return V((rx * math.copysign(abs(c) ** (2 / p), c), ry * math.copysign(abs(s) ** (2 / p), s)))
def loft(k, secs, mat, M=Matrix(), p=4, n=64, part=None, push=None, caps=(True, True), angle=38):
    """a round-cornered tub through sections (half x, half y, z[, middle x, middle y]); go up the outside and down the inside for a hollow one"""
    bm = bmesh.new(); rows = []
    for s in secs:
        row = []
        for i in range(n): q = se(i / n * TAU, s[0], s[1], p); v = V((q.x + (s[3] if len(s) > 3 else 0), q.y + (s[4] if len(s) > 4 else 0), s[2])); row.append(bm.verts.new(push(v) if push else v))
        rows.append(row)
    for a, b in zip(rows, rows[1:]): [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]
    if caps[0]: bm.faces.new(rows[0][::-1])
    if caps[1]: bm.faces.new(rows[-1])
    return fin(k, bm, mat, M, angle, part)
def melt(k, balls, mat, M=Matrix(), vox=.05, it=4, tris=6000, part=None):
    """balls (x, y, z, r[, sx, sy, sz]) melted into one skin"""
    import biscuit_fur as BF
    return fin(k, BF.flesh(balls, vox, it, tris), mat, M, 180, part)
def bend(k, n0, f):
    """moves every corner of the pieces made since n0, in prop space"""
    for o in k.pieces[n0:]:
        W = o.matrix_world.copy(); o.data.transform(W); o.matrix_world = Matrix()
        for v in o.data.vertices: v.co = f(v.co)

# ---- lockers: 1.94 wide, 7.4 high, 1.35 deep, back on y = 0, front to -Y. "door" swings on its left edge; "stuff" is what is inside
def locker(k, num, seed):
    q = random.Random(seed); w, h, d, z0 = 1.94, 7.4, 1.3, .3
    block(k, (w, .06, h - z0), "lockin", T(0, -.05, (h + z0) / 2), .01, "body", 1)
    for s in (-1, 1): block(k, (.07, d - .02, h - z0), "lockd", T(s * (w / 2 - .035), -d / 2 - .01, (h + z0) / 2), .018, "body", 2)
    for z in (z0 + .035, h - .035): block(k, (w, d, .07), "lockd", T(0, -d / 2, z), .018, "body", 2)
    block(k, (w - .14, d - .12, .05), "lockd", T(0, -d / 2, 5.75), .012, "body", 1); block(k, (w - .06, d - .1, z0), "rubberk", T(0, -d / 2 + .03, z0 / 2), .02, "body", 1)
    M = T(0, -d - .035, 0); dw, dh = w - .09, h - z0 - .1; zc = (h + z0) / 2
    block(k, (dw, .07, dh), "lock", M @ T(0, 0, zc), .025, "door", 3)                                    # the door, a pressed panel on it, louvres, latch, dial, number, hinges
    for (cx, cz, a, b) in ((0, 3.05, 1.42, 4.3),):
        L = [(cx - a / 2, cz - b / 2), (cx + a / 2, cz - b / 2), (cx + a / 2, cz + b / 2), (cx - a / 2, cz + b / 2)]; pipe(k, [(x, -.03, z) for x, z in soft(L, .14, 5, True)], .035, "lock", M, True, 6, "door", flat=.8)
    for zz in (6.55, 6.35, 6.15, 1.95, 1.75, 1.55): block(k, (1.02, .09, .10), "lockd", M @ T(0, -.035, zz) @ R("X", -32), .025, "door", 2); block(k, (1.0, .02, .05), "lockin", M @ T(0, -.037, zz - .07), .005, "door", 1)
    slab(k, rect(.34, .92), .03, "steeld", M @ T(.60, -.035, 3.75) @ UPR, .08, .01, "door"); block(k, (.13, .13, .46), "zsteel", M @ T(.60, -.11, 3.66), .05, "door"); turn(k, [(.01, 0), (.135, 0), (.135, .05), (.10, .07), (.09, .12), (.01, .12)], "rubberk", M @ T(.60, -.06, 4.05) @ UPR, 28, .012, 2, part="door"); block(k, (.018, .02, .07), "zplate", M @ T(.60, -.185, 4.09), .004, "door", 1)
    slab(k, rect(.62, .34), .025, "zplate", M @ T(-.12, -.035, 5.72) @ UPR, .05, .008, "door"); words(k, str(num), .21, .018, "ink", M @ T(-.12, -.066, 5.72) @ UPR, part="door", bev=.003, res=3)
    for z in (1.1, 3.8, 6.6): rod(k, (-dw / 2 - .01, -d - .065, z - .16), (-dw / 2 - .01, -d - .065, z + .16), .035, "steeld", "door", 10)
    if seed % 3 == 1: puff(k, [(.25 * (1 if i % 2 == 0 else .45) * math.sin(i * math.pi / 5), .25 * (1 if i % 2 == 0 else .45) * math.cos(i * math.pi / 5)) for i in range(10)], .03, "booky", M @ T(-.45, -.036, 4.72) @ R("Y", 12) @ UPR, "door", 3)
    if seed % 3 == 2: slab(k, rect(.5, .62), .012, "note1", M @ T(-.3, -.036, 4.6) @ R("Y", -6) @ UPR, .02, .004, "door"); slab(k, rect(.42, .40), .006, "note3", M @ T(-.3, -.05, 4.66) @ R("Y", -6) @ UPR, .02, .002, "door"); ball(k, .05, "pinr", M @ T(-.3, -.06, 4.92), (1, .5, 1), 2, "door")
    for i, (c, t_) in enumerate((("bookr", .2), ("bookg", .26), ("booky", .16), ("note3", .22))): x = -.72 + sum((.2, .26, .16, .22)[:i]) + t_ / 2 + .02 * i; hh = 1.1 - .12 * ((i + seed) % 3); block(k, (t_, .8, hh), c, T(x, -.62, 5.78 + hh / 2) @ R("Y", 0 if i < 3 else 9), .025, "stuff", 2)
    cushion(k, (1.1, .5, 2.5), "jacket", T(.0, -.5, 3.7), n=12, power=3, wrinkle=.09); k.pieces[-1]["part"] = "stuff"; rod(k, (0, -.5, 5.72), (0, -.5, 4.95), .025, "zsteel", "stuff", 8); block(k, (1.3, .9, .5), "bookg", T(.05, -.65, .65), .06, "stuff"); block(k, (1.1, .8, .16), "bookr", T(-.05, -.65, .98) @ R("Z", 9), .03, "stuff")
    k.pivots = {"door": {"at": [-dw / 2, -d, 0], "axis": [0, 0, 1]}}
for i_, nm in enumerate("abc"): MAKE["af_locker_" + nm] = lambda k, i_=i_: locker(k, (14, 27, 31)[i_], i_); PARTS.add("af_locker_" + nm)

@prop("af_mop_bucket")
def bucket(k):    # the janitor's pail on wheels with its wringer: 2.0 x 2.9 x 2.9, long side along y
    S_ = [(.78, 1.08, .36), (.84, 1.16, .46), (.98, 1.34, 1.7), (1.06, 1.42, 1.74), (1.06, 1.42, 1.84), (.97, 1.33, 1.84), (.95, 1.30, 1.66), (.80, 1.10, .52)]
    loft(k, S_, "pail", p=5, n=72, caps=(True, True)); loft(k, [(.99, 1.355, 1.35), (1.005, 1.375, 1.38), (1.01, 1.385, 1.46), (.995, 1.37, 1.5)], "paild", p=5, n=72, caps=(True, True)); loft(k, [(.90, 1.24, 1.2), (.925, 1.265, 1.42)], "greyw", p=5, n=48)
    for sx in (-1, 1):
        for sy in (-1, 1): M = T(sx * .66, sy * .92, 0); turn(k, [(.01, -.09), (.17, -.09), (.19, -.05), (.19, .05), (.17, .09), (.01, .09)], "rubberk", M @ T(0, 0, .19) @ R("Z", 25 * sx * sy) @ R("Y", 90), 28, .02, 3); block(k, (.3, .2, .1), "steeld", M @ T(0, 0, .42), .03); rod(k, tuple(M @ V((-.13, 0, .19))), tuple(M @ V((.13, 0, .19))), .035, "zsteel")
    W = T(0, .62, 0)                                                                                    # the wringer hangs on the back rim
    for s in (-1, 1): block(k, (.09, 1.15, 1.05), "paild", W @ T(s * .84, 0, 2.05), .04)
    for y in (-.56, .56): block(k, (1.62, .08, 1.05), "paild", W @ T(0, y, 2.05), .03)
    for i in range(6): block(k, (.10, .06, .9), "pail", W @ T(-.62 + i * .25, -.61, 2.03), .02, seg=2)
    for i in range(5): rod(k, (-.8, .62 - .42 + i * .21, 1.62), (.8, .62 - .42 + i * .21, 1.62), .05, "steeld", seg=8)
    turn(k, [(.01, -.06), (.2, -.06), (.2, .06), (.01, .06)], "zsteel", W @ T(.95, 0, 2.3) @ R("Y", 90), 24, .02); pipe(k, [(1.0, .62, 2.3), (1.02, .5, 2.8), (1.02, .25, 3.5)], .055, "zsteel", sub=5); turn(k, [(.01, -.26), (.085, -.26), (.1, 0), (.085, .26), (.01, .26)], "pinr", T(1.02, .16, 3.72) @ R("X", 20), 16)
    slab(k, rect(.92, .62), .02, "zplate", T(0, -1.285, .98) @ R("X", 84), .06, .006); slab(k, [(-.26, -.2), (.26, -.2), (0, .25)], .016, "ink", T(0, -1.31, .97) @ R("X", 84), .05, .005); slab(k, [(-.03, -.08), (.03, -.08), (.045, .1), (-.045, .1)], .012, "pail", T(0, -1.33, .99) @ R("X", 84), .01, .003); ball(k, .035, "pail", T(0, -1.325, .84), (1, .4, 1), 2)
@prop("af_mop", True)
def mop(k):       # grip at the origin, pole along z: up .9, down 4.6; "strands" hang from the clamp, so they can keep hanging while the pole points
    rod(k, (0, 0, .9), (0, 0, -4.35), .085, "ashpole", "pole", 14); ball(k, .1, "ashpole", T(0, 0, .9), part="pole"); turn(k, [(.01, -.05), (.1, -.05), (.1, .5), (.01, .5)], "pinr", T(0, 0, .35), 16, .02, part="pole")
    block(k, (.9, .22, .28), "steeld", T(0, 0, -4.45), .06, "pole"); block(k, (.98, .1, .1), "zsteel", T(0, 0, -4.56), .03, "pole"); q = random.Random(4)
    for i in range(64):
        a = q.random() * TAU; x0 = q.uniform(-.42, .42); r = q.uniform(.1, .62); l = q.uniform(1.0, 1.45); x1, y1 = x0 * 1.5 + math.cos(a) * r * .5, math.sin(a) * r * .8; w = [q.uniform(-.07, .07) for _ in range(4)]
        pipe(k, [(x0, math.sin(a) * .07, -4.5), (x0 * 1.2 + w[0], y1 * .55, -4.72), (x1 + w[1], y1 * .95, -4.5 - l * .5), (x1 + w[2], y1 + w[3], -4.5 - l * .78), (x1 * 1.05, y1 * 1.05, -4.5 - l)], .05, "moppy" if i % 3 else "mopd", sub=3, seg=6, part="strands")
    k.pivots = {"strands": {"at": [0, 0, -4.5], "axis": [1, 0, 0]}}
@prop("af_banner")
def banner(k):    # 11.4 x 2.5, hangs in folds from a rope; middle of its top edge at the origin
    n0 = len(k.pieces); bm = bmesh.new(); nx, nz = 120, 24; G = [[bm.verts.new((-5.5 + 11 * i / nx, s_ * .02, -.15 - 2.15 * j / nz)) for i in range(nx + 1)] for s_ in (-1, 1) for j in range(nz + 1)]; G = (G[:nz + 1], G[nz + 1:])
    for g in G:
        for j in range(nz): [bm.faces.new((g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i])) for i in range(nx)]
    for j in range(nz): [bm.faces.new((G[0][j][i], G[0][j + 1][i], G[1][j + 1][i], G[1][j][i])) for i in (0, nx)]
    for i in range(nx): [bm.faces.new((G[0][j][i], G[0][j][i + 1], G[1][j][i + 1], G[1][j][i])) for j in (0, nz)]
    fin(k, bm, "bannerb", angle=60)
    for z in (-.30, -2.15): pipe(k, [(-5.4 + i * .18, -.03, z) for i in range(61)], .035, "zcream", seg=6, flat=.6)
    words(k, "EYES OPEN!", .96, .05, "zcream", T(0, -.10, -1.24) @ UPR, bev=.012, space=1.0, res=5)
    for s in (-1, 1): x = s * 4.96; loft(k, [(.40, .24, 0), (.40, .24, .03)], "zplate", T(x, -.06, -1.24) @ UPR, p=2.2, n=32); turn(k, [(.01, 0), (.15, 0), (.13, .04), (.01, .05)], "ink", T(x, -.09, -1.24) @ UPR, 24, .01, 2); ball(k, .04, "zplate", T(x + .05, -.14, -1.17), sub=2)   # a wide open eye at each end
    sag = lambda x: -.34 * (1 - (x / 5.5) ** 2); bend(k, n0, lambda p: V((p.x, p.y + .07 * math.sin(p.x * 2.3 + .6) * (.35 - p.z * .5) + .05 * math.sin(p.x * 5.1 + p.z), p.z + sag(p.x))))
    for i in range(12): x = -5.3 + i * 10.6 / 11; ring(k, .09, .022, "zsteel", T(x, -.01, -.24 + sag(x)) @ UPR, 16, 6); ring(k, .13, .024, "rope", T(x, 0, -.13 + sag(x)) @ R("Y", 90) @ R("X", 20), 14, 6)
    pipe(k, [(x, 0, sag(x)) for x in [-5.5 + i * 11 / 30 for i in range(31)]], .045, "rope", seg=8); [pipe(k, [(s * 5.5, 0, 0), (s * 5.8, 0, .12), (s * 6.1, 0, .3)], .045, "rope", seg=8) for s in (-1, 1)]
@prop("af_school_door", True)
def sdoor(k):     # a pair of swing doors in their frame, 7.6 wide, 9 high; leaves "doorL" and "doorR" turn on their outer edges
    for s in (-1, 1): block(k, (.36, .6, 8.6), "frameW", T(s * 3.6, 0, 4.3), .06, "body")
    block(k, (7.56, .6, .4), "frameW", T(0, 0, 8.72), .06, "body"); block(k, (7.9, .7, .2), "framed", T(0, 0, 9.0), .05, "body")
    for s, p_ in ((-1, "doorL"), (1, "doorR")):
        x = s * 1.71
        for dx, dz, w, h in ((-1.32, 4.25, .76, 8.4), (1.32, 4.25, .76, 8.4), (0, 7.95, 2.0, 1.0), (0, 2.1, 2.0, 4.1)): block(k, (w, .26, h), "doorb", T(x + dx, 0, dz), .03, p_)
        block(k, (1.92, .05, 3.34), "paneglow", T(x, .02, 5.8), .005, p_, 1)
        for a, b, c, d in ((0, 7.42, 2.06, .12), (0, 4.2, 2.06, .12), (-.98, 5.8, .12, 3.3), (.98, 5.8, .12, 3.3)): block(k, (c, .36, d), "frameW", T(x + a, 0, b), .035, p_)
        for dx in (-.5, 0, .5): rod(k, (x + dx, -.02, 4.2), (x + dx, -.02, 7.4), .016, "steeld", p_, 6)
        for z in (4.9, 5.5, 6.1, 6.7): rod(k, (x - .95, -.02, z), (x + .95, -.02, z), .016, "steeld", p_, 6)
        pipe(k, [(x - 1.35, -.16, 3.62), (x - 1.3, -.36, 3.62), (x - 1.1, -.4, 3.62), (x + 1.1, -.4, 3.62), (x + 1.3, -.36, 3.62), (x + 1.35, -.16, 3.62)], .09, "zsteel", part=p_, seg=12); [block(k, (.28, .1, .5), "steeld", T(x + q_ * 1.35, -.16, 3.62), .04, p_) for q_ in (-1, 1)]
        slab(k, rect(2.9, 1.1), .03, "zsteel", T(x, -.13, .75) @ UPR, .05, .01, p_); [ball(k, .035, "steeld", T(x + a * 1.35, -.165, .75 + b * .45), sub=1, part=p_) for a in (-1, 1) for b in (-1, 1)]
    k.pivots = {"doorL": {"at": [-3.42, 0, 0], "axis": [0, 0, 1]}, "doorR": {"at": [3.42, 0, 0], "axis": [0, 0, 1]}}
@prop("af_school_window")
def swin(k):      # fills a hole 3.6 x 7.6 (bottom at z 0), room side to -Y: deep casing, 2 x 4 panes, a tilted vent at the top, a sill
    for s in (-1, 1): block(k, (.3, .5, 8.0), "frameW", T(s * 1.86, -.1, 3.8), .05)
    block(k, (4.2, .55, .34), "frameW", T(0, -.12, 7.72), .05); block(k, (4.5, .95, .2), "frameW", T(0, -.3, -.1), .06); block(k, (4.1, .2, .3), "framed", T(0, -.1, -.34), .04)
    block(k, (.13, .2, 5.5), "frameW", T(0, .02, 2.75), .035)
    for z in (1.83, 3.66): block(k, (3.5, .2, .12), "frameW", T(0, .02, z), .035)
    block(k, (3.5, .26, .18), "frameW", T(0, 0, 5.52), .04); M = T(0, 0, 5.66) @ R("X", 16)                 # the vent leans into the room
    for a, c, w, h in ((0, .07, 3.4, .14), (0, 1.75, 3.4, .14), (-1.64, .9, .14, 1.7), (1.64, .9, .14, 1.7), (0, .9, .11, 1.7)): block(k, (w, .14, h), "frameW", M @ T(a, 0, c), .035)
    pipe(k, [(0, -.5, 7.3), (.1, -.52, 6.9), (.1, -.5, 6.0)], .02, "rope", sub=4, seg=6); [block(k, (.34, .1, .09), "zsteel", T(s * .22, -.11, 2.9), .03) for s in (-1, 1)]; block(k, (.1, .14, .3), "steeld", T(0, -.12, 2.9), .03)
@prop("af_radiator")
def radiator(k):  # old ribbed iron, 3.4 x .7 x 2.3, wall at y = 0
    for i in range(10): x = -1.4 + i * .31; cushion(k, (.27, .5, 1.95), "rad", T(x, -.42, 1.2), n=8, power=3.4, wrinkle=0)
    for z in (.38, 2.0): rod(k, (-1.5, -.42, z), (1.5, -.42, z), .13, "rad")
    for s in (-1, 1): [pipe(k, [(s * 1.4, -.42 + y, .3), (s * 1.42, -.42 + y * 1.5, 0)], .06, "rad") for y in (-.15, .15)]
    pipe(k, [(1.5, -.42, .38), (1.75, -.42, .38), (1.8, -.42, 0)], .07, "zsteel", sub=4); turn(k, [(.01, 0), (.14, 0), (.16, .06), (.12, .2), (.01, .2)], "steeld", T(1.72, -.42, .46), 18, .02)
@prop("af_notice_board")
def board(k):     # 5.4 x 3.6, back on y = 0, middle at the origin: a cork board in a town where nobody may nap
    slab(k, rect(5.2, 3.4), .08, "cork", UPR, .03, .01)
    for a, c, w, h in ((0, 1.72, 5.5, .22), (0, -1.72, 5.5, .22), (-2.66, 0, .22, 3.6), (2.66, 0, .22, 3.6)): block(k, (w, .2, h), "oakf", T(a, -.08, c), .05)
    def page(x, z, w, h, c, a): M = T(x, -.085, z) @ R("Y", a) @ UPR; slab(k, rect(w, h), .012, c, M, .015, .004); ball(k, .06, "pinr", T(x, -.13, z) @ R("Y", a) @ T(0, 0, h / 2 - .1), (1, .7, 1), 2); return M @ T(0, 0, .014)
    M = page(-1.55, .25, 1.6, 2.3, "note1", -3); ball(k, .5, "booky", M @ T(0, .28, 0), (1, 1, .03), 3); [pipe(k, [(s * .30, .40, .02), (s * .2, .34, .02), (s * .09, .40, .02)], .028, "ink", M, seg=6, sub=4) for s in (-1, 1)]; ball(k, .17, "ink", M @ T(0, .1, .012), (1, 1.15, .06)); ring(k, .62, .055, "pinr", M @ T(0, .28, .02), 48, 8); rod(k, tuple(M @ V((-.43, .71, .03))), tuple(M @ V((.43, -.15, .03))), .055, "pinr"); words(k, "NO YAWNING", .145, .012, "ink", M @ T(0, -.72, .006), bev=.002, res=3)
    M = page(.35, .85, 1.5, 1.15, "note3", 4); words(k, "NAP = F", .215, .012, "ink", M @ T(0, .05, .006), bev=.002, res=3); [block(k, (1.1 - i * .25, .035, .008), "ink", M @ T(-.05, -.25 - i * .12, .004), .003, seg=1) for i in range(2)]
    M = page(.2, -.75, 1.25, 1.5, "note2", -6); words(k, "LOST", .24, .012, "ink", M @ T(0, .42, .006), bev=.002, res=3); cushion(k, (.7, .5, .05), "note1", M @ T(0, -.02, .02), n=8, power=3); [block(k, (.9 - i * .2, .035, .008), "ink", M @ T(0, -.42 - i * .11, .004), .003, seg=1) for i in range(2)]                                                 # somebody lost a pillow
    M = page(1.8, .2, 1.2, 1.7, "note4", 2); turn(k, [(.01, 0), (.3, 0), (.3, .012), (.01, .012)], "note1", M @ T(0, .25, .002), 32, .004, 1); [rod(k, tuple(M @ V((0, .25, .02))), tuple(M @ V((a, .25 + b, .02))), .018, "ink", seg=6) for a, b in ((0, .2), (.12, .06))]; words(k, "3 AM", .24, .012, "ink", M @ T(0, -.28, .006), bev=.002, res=3); block(k, (.8, .035, .008), "ink", M @ T(0, -.55, .004), .003, seg=1); page(1.75, -1.15, 1.0, .6, "note1", -4)
@prop("af_paper_plane")
def plane(k):     # 1 long, nose to -Y
    def fl(P_, c="note1"): bm = bmesh.new(); a = [bm.verts.new(p) for p in P_]; b = [bm.verts.new(V(p) + V((0, 0, .014))) for p in P_]; bm.faces.new(a[::-1]); bm.faces.new(b); [bm.faces.new((a[i - 1], a[i], b[i], b[i - 1])) for i in range(len(a))]; fin(k, bm, c, angle=20)
    for s in (-1, 1): fl([(s * .012, -.55, 0), (s * .40, .42, .10), (s * .05, .48, .0)]); fl([(s * .012, -.55, .002), (s * .05, .48, .002), (s * .012, .46, -.2)]); fl([(s * .012, -.50, .02), (s * .20, .05, .068), (s * .06, .40, .018)], "note3")

# ---- bath
@prop("af_bath")
def bath(k):      # roll-top tub on claw feet, 4.7 x 8.6, rim at 2.85, inside 3.8 x 7.7 with its floor at .6; long side along y
    out = [(1.15, 3.0, .42), (1.5, 3.45, .46), (1.85, 3.85, .8), (2.02, 4.02, 1.5), (2.1, 4.08, 2.35), (2.12, 4.1, 2.62)]; rim = [(2.12 + .14 + .13 * math.cos(a), 4.1 + .10 + .13 * math.cos(a), 2.74 + .12 * math.sin(a)) for a in [math.radians(-110 + i * 26) for i in range(12)]]; inn = [(1.95, 3.93, 2.7), (1.9, 3.88, 2.3), (1.78, 3.75, 1.2), (1.5, 3.4, .68), (1.1, 2.9, .6)]
    loft(k, out + rim + inn, "porc", p=3.2, n=112, angle=70)
    for sx in (-1, 1):
        for sy in (-1, 1):
            M = T(sx * 1.45, sy * 2.95, 0) @ R("Z", math.degrees(math.atan2(sy, sx)) ); pipe(k, [(-.12, 0, .8), (.2, 0, .72), (.36, 0, .45), (.22, 0, .25), (.34, 0, .14)], lambda u: .17 - .06 * u, "claw", M, sub=5, seg=14); ball(k, .2, "claw", M @ T(.38, 0, .16), (1.1, 1, .8)); [pipe(k, [(.3, y * .5, .28), (.5, y, .24), (.62, y * 1.15, .05)], lambda u: .062 - .03 * u, "claw", M, sub=4, seg=8) for y in (-.13, 0, .13)]
@prop("af_bath_taps")
def taps(k):      # stand pipes for the tub's far end, floor at 0, spout to -Y at z 3.9
    for s in (-1, 1): rod(k, (s * .55, 0, 0), (s * .55, 0, 3.4), .1, "zsteel", seg=16); turn(k, [(.01, 0), (.26, 0), (.24, .07), (.12, .12), (.01, .12)], "zsteel", T(s * .55, 0, 0), 24, .02); M = T(s * .55, 0, 3.55); [rod(k, tuple(M @ V((math.cos(a) * -.3, math.sin(a) * -.3, .12))), tuple(M @ V((math.cos(a) * .3, math.sin(a) * .3, .12))), .05, "zsteel") for a in (.4, .4 + math.pi / 2)]; ball(k, .11, "pinr" if s < 0 else "doorb", M @ T(0, 0, .18), (1, 1, .5)); turn(k, [(.01, -.2), (.17, -.2), (.15, .1), (.01, .12)], "zsteel", M, 20, .03)
    rod(k, (-.55, 0, 3.1), (.55, 0, 3.1), .1, "zsteel", seg=16); pipe(k, [(0, 0, 3.1), (0, 0, 3.7), (0, -.25, 4.15), (0, -.75, 4.2), (0, -1.0, 3.9)], .11, "zsteel", sub=6, seg=14); turn(k, [(.1, -.06), (.15, -.06), (.15, .06), (.1, .06)], "zsteel", T(0, -1.01, 3.86) @ R("X", -20), 18, .02)
def froth(seed, boxes, n, r0, r1): q = random.Random(seed); return [(q.uniform(x0, x1), q.uniform(y0, y1), q.uniform(z0, z1), q.uniform(r0, r1)) for (x0, x1, y0, y1, z0, z1), m in zip(boxes, n) for _ in range(m)]
def bubbles(k, seed, L, n, part=None):
    q = random.Random(seed)
    for _ in range(n): x, y, z, r = q.choice(L)[:4]; a = q.random() * TAU; e = q.uniform(.2, .9); ball(k, q.uniform(.05, .13), "bubble" if q.random() < .6 else "foamb", T(x + r * .93 * math.cos(a) * math.sqrt(1 - e * e), y + r * .93 * math.sin(a) * math.sqrt(1 - e * e), z + r * .93 * e), sub=2, part=part)
@prop("af_foam")
def foam(k):      # lies in af_bath (same origin), top at 2.75; low round the person who sits at y 1.9, heaped at the foot end and along the sides
    q = random.Random(3); L = []
    for _ in range(1100):
        a = q.random() * TAU; u = math.sqrt(q.random()); x, y = se(a, 1.78 * u, 3.76 * u, 3.2); near = math.hypot(x / 1.3, (y - 1.5) / 1.5); hi = max(0, min(1, (near - .9) / .8)) * (.55 + .45 * noise.noise(V((x * .9, y * .9, 3)))); L.append((x, y, 2.46 + hi * (1.5 if y < -1.6 else .9) * q.uniform(.45, 1), q.choice((.10, .13, .16, .21))))
    L += [(x * .3, y * .3, 2.28 + .5 * max(0, min(1, (math.hypot(x * .3 / 1.3, (y * .3 - 1.5) / 1.5) - 1) / .8)) * (1.5 if y < -5 else .7) * (.5 + .5 * noise.noise(V((x * .27, y * .27, 3)))), .34) for x in range(-5, 6) for y in range(-12, 13) if abs(x * .3) < 1.6]; melt(k, L, "foamw", vox=.042, it=1, tris=19500); bubbles(k, 5, L[:1100], 90)
@prop("af_foam_slide")
def foam2(k):     # a tongue of foam over the tub's rim: top at the origin, hangs 1.5 down -X side... outside is -X
    L = froth(8, [(-.3, .35, -.6, .6, -.02, .16), (-.42, -.22, -.45, .45, -.7, .05), (-.40, -.26, -.2, .28, -1.35, -.6)], (90, 90, 46), .08, .18) + [(0, 0, .0, .26), (-.3, 0, -.3, .2), (-.33, 0, -.7, .15)]; melt(k, L, "foamw", vox=.028, it=1, tris=8000); bubbles(k, 2, L, 24)
@prop("af_foam_hat")
def foam3(k):     # a dollop: on a head, a nose, a duck; 1.1 across, flat underneath at the origin
    L = froth(4, [(-.34, .34, -.34, .34, .08, .22), (-.16, .18, -.16, .16, .3, .48)], (70, 24), .08, .17) + [(0, 0, .2, .3), (.05, 0, .66, .11), (.11, .02, .78, .06)]; melt(k, L, "foamw", vox=.024, it=1, tris=7000); bubbles(k, 9, L, 14)
@prop("af_rubber_duck")
def rduck(k):     # 1.0 long, bill to -Y, waterline at the origin
    melt(k, [(0, .05, .12, .36, 1, 1.2, .82), (0, -.1, .2, .28), (0, .38, .26, .17, .9, 1, .9), (0, .5, .38, .09), (0, -.2, .42, .2), (0, -.22, .62, .25)], "duckyel", vox=.028, it=5, tris=5000)
    for s in (-1, 1): melt(k, [(s * .32, .05, .2, .15, .5, 1.3, .8), (s * .33, .22, .27, .1, .5, 1.3, .8)], "duckyel", vox=.025, it=3, tris=900); ball(k, .055, "ink", T(s * .13, -.42, .70), (.8, .5, 1.2)); ball(k, .018, "zplate", T(s * .12, -.452, .725), sub=2)
    ball(k, .13, "duckbill", T(0, -.50, .60), (1.05, .95, .36)); ball(k, .11, "duckbill", T(0, -.48, .55), (.9, .85, .3))
@prop("af_bath_rack")
def rack(k):      # a board across the tub, 5 wide, lies on the rim at z 0: sponge, soap, brush, bottle
    for y in (-.42, 0, .42): block(k, (5.0, .34, .1), "oak", T(0, y, .05), .035)
    for x in (-2.0, 2.0): block(k, (.3, 1.3, .1), "oakd", T(x, 0, -.05), .03)
    bm = melt(k, [(-1.2 + a * .2, -.05 + b * .2, .28 + c * .14, .17) for a in range(-2, 3) for b in (-1, 0, 1) for c in (0, 1)], "sponge", vox=.04, it=3, tris=3000); q = random.Random(2); [ball(k, q.uniform(.03, .06), "sponged", T(-1.2 + q.uniform(-.5, .5), -.05 + q.uniform(-.3, .3), .575), (1, 1, .3), 2) for _ in range(22)]
    turn(k, [(.01, 0), (.36, 0), (.42, .06), (.38, .1), (.3, .06), (.01, .05)], "zplate", T(.1, .05, .1), 32, .02); cushion(k, (.52, .34, .2), "soap", T(.1, .05, .26) @ R("Z", 20), n=10, power=3.4, wrinkle=0)
    M = T(1.05, -.05, .1) @ R("Z", 12); turn(k, [(.01, 0), (.25, 0), (.27, .1), (.27, .75), (.12, .95), (.1, 1.05), (.01, 1.05)], "bottle", M, 32, .05, 4); turn(k, [(.01, 1.04), (.12, 1.04), (.12, 1.26), (.01, 1.26)], "zplate", M, 24, .03); loft(k, [(.16, .2, 0), (.16, .2, .02)], "zplate", M @ T(0, -.265, .42) @ UPR, p=2.4, n=28)

# ---- bridge and lake
@prop("af_bridge_rail")
def brail(k):     # one bay of the hand rail, 5.9 long along y, post at y 0, deck side to -X, deck top at z 0
    block(k, (.42, .42, 7.0), "deckd", T(0, 0, -.4), .06); block(k, (.56, .56, .12), "railw", T(0, 0, 3.14), .04); loft(k, [(.24, .24, 3.2), (.22, .22, 3.3), (.02, .02, 3.5)], "railw", p=8, n=32)
    block(k, (.5, 5.9, .16), "railw", T(0, 2.95, 2.86), .05); block(k, (.16, 5.5, .2), "deckd", T(0, 2.95, 2.62), .04); block(k, (.16, 5.5, .22), "deckd", T(0, 2.95, .45), .04)
    l = math.hypot(2.72, 1.95); a = math.degrees(math.atan2(1.95, 2.72))
    for y in (1.58, 4.32):
        for s in (-1, 1): block(k, (.12, l, .17), "railw", T(.02 * s, y, 1.53) @ R("X", s * a), .03)
        turn(k, [(.01, -.14), (.09, -.14), (.09, .14), (.01, .14)], "ironk", T(0, y, 1.53) @ R("Y", 90), 12, .02)
    block(k, (.18, .18, 2.0), "deckd", T(0, 2.95, 1.53), .03)
    for z in (2.62, .45, -.35): [turn(k, [(.01, 0), (.085, 0), (.07, .05), (.01, .06)], "ironk", T(s * .21, 0, z) @ R("Y", s * 90), 10, .012, 2) for s in (-1, 1)]
    ring(k, .29, .05, "rope", T(0, 0, 1.95), 28, 8); ring(k, .29, .05, "rope", T(0, 0, 2.05), 28, 8); ring(k, .29, .05, "rope", T(0, 0, 2.15), 28, 8)
@prop("af_bridge_deck")
def bdeck(k):     # 6 long (y 0 to 6), 5.4 wide, top at z 0: worn boards with gaps and nails on two beams
    q = random.Random(6); n = 8; w = 6 / n
    for i in range(n):
        y = (i + .5) * w; l = 5.3 + q.uniform(0, .25); M = T(q.uniform(-.06, .06), y, -.13 - q.uniform(0, .025)) @ R("Z", q.uniform(-.5, .5)); block(k, (l, w - .07, .22), "deck" if i % 3 else "railw", M, .045)
        for s in (-1, 1): [ball(k, .04, "ironk", T(s * 2.05, y + d, -.015), (1, 1, .5), 1) for d in (-.17, .17)]
        if i % 2: pipe(k, [(-.9 + q.uniform(-.8, 1), y + .03, -.014), (.2 + q.uniform(-.2, .5), y - .02, -.012), (1.1, y + .04, -.014)], .012, "deckd", sub=4, seg=5)
    for s in (-1, 1): block(k, (.4, 6.0, .55), "deckd", T(s * 2.05, 3, -.52), .05)
@prop("af_reeds")
def reeds(k):     # a clump at the water's edge, 3 across, 4.4 high
    q = random.Random(12)
    for c, n in (("reed", 46), ("reedd", 30)):
        for _ in range(n):
            a, r = q.random() * TAU, 1.3 * math.sqrt(q.random()); x, y = r * math.cos(a), r * math.sin(a); h = q.uniform(1.8, 3.9); b = V((math.cos(a + q.uniform(-.8, .8)), math.sin(a + q.uniform(-.8, .8)), 0)) * h * q.uniform(.08, .32); pipe(k, [(x, y, -.2), (x + b.x * .15, y + b.y * .15, h * .4), (x + b.x * .5, y + b.y * .5, h * .78), (x + b.x, y + b.y, h)], lambda u: .062 * (1 - u) ** .6 + .004, c, sub=3, seg=5, flat=.35)
    for i in range(9): a, r = i * 2.4, .25 + i * .1; x, y = r * math.cos(a), r * math.sin(a); h = 3.0 + .17 * (i * 5 % 9); rod(k, (x, y, -.2), (x * 1.2, y * 1.2, h), .03, "reedd", seg=6); turn(k, [(.01, 0), (.1, .04), (.115, .3), (.1, .62), (.01, .68)], "cattail", T(x * 1.2, y * 1.2, h), 14, .04, 3); rod(k, (x * 1.2, y * 1.2, h + .6), (x * 1.22, y * 1.22, h + .95), .016, "reed", seg=5)
@prop("af_lake_rocks")
def lrocks(k):    # three boulders and small stones, 6 across, water at z 0
    def rock(x, y, z, r, s, sq, mat):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1); q = random.Random(s); D = [(V((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, .8) + .2)).normalized(), q.uniform(.55, .86)) for _ in range(20)]                                 # cut flat by planes: a boulder, not a ball
        for v in bm.verts:
            for n_, d in D:
                e = v.co.dot(n_) - d
                if e > 0: v.co -= n_ * e * .93
            v.co *= 1 + .05 * noise.noise(v.co * 2.4 + V((s, 0, 0))); v.co = V((v.co.x * r * sq[0], v.co.y * r * sq[1], v.co.z * r * sq[2]))
        fin(k, bm, mat, T(x, y, z), 24)
    rock(-1.2, .2, .35, 1.7, 1, (1.0, .85, 1.25), "rocka"); rock(1.5, .5, .15, 1.3, 2, (1, .9, 1.0), "rockb"); rock(.4, -1.2, .0, .85, 3, (1.2, .9, .6), "rocka")
    for i in range(7): rock(-2.9 + i * .95, -1.3 - .5 * math.sin(i * 2.1), -.05, .22 + .09 * (i % 3), 5 + i, (1.2, 1, .7), ("rocka", "rockb")[i % 2])
@prop("af_mallard")
def mallard(k):   # a drake on the water, 1.9 long, bill to -Y, waterline at the origin
    melt(k, [(0, .1, .12, .5, .86, 1.45, .72), (0, .55, .22, .34, .8, 1.3, .7)], "mbody", vox=.035, it=5, tris=3500); melt(k, [(0, .28, .36, .38, .78, 1.55, .5), (0, .72, .36, .2, .8, 1.5, .55)], "mback", vox=.03, it=5, tris=2200); melt(k, [(0, -.42, .16, .36, .92, .85, .9), (0, -.5, .36, .24)], "mbreast", vox=.03, it=4, tris=1800)
    melt(k, [(0, -.52, .62, .155), (0, -.55, .74, .15), (0, -.6, .9, .2, .95, 1.1, 1), (0, -.68, .93, .17)], "mhead", vox=.024, it=4, tris=2400); ring(k, .175, .032, "mring", T(0, -.515, .56) @ R("X", 14), 32, 8)
    pipe(k, [(0, -.82, .9), (0, -.98, .86), (0, -1.14, .85)], lambda u: .085 + .02 * math.sin(u * 3), "mbill", sub=4, seg=12, flat=.5)
    for s in (-1, 1):
        ball(k, .034, "ink", T(s * .165, -.74, .98), (.6, 1, 1), 2); ball(k, .010, "zplate", T(s * .186, -.752, .992), sub=1); melt(k, [(s * .36, .15 + i * .17, .30 + .012 * i, .2 - .025 * i, .35, 1.25, .8) for i in range(5)], "mback", vox=.026, it=3, tris=1400)
        for j in range(3): pipe(k, [(s * .05 * j, .95, .32), (s * (.06 * j + .03), 1.2, .38 - .05 * j), (s * (.07 * j + .03), 1.38, .44 - .09 * j)], lambda u: .07 * (1 - u) + .012, "mtail" if j < 2 else "mring", sub=3, seg=8, flat=.4)
@prop("af_maple_leaf")
def leaf(k):      # .8 across, curled, lies on z 0, stalk to -Y
    H = [(0, -.28), (.16, -.34), (.13, -.22), (.38, -.20), (.30, -.10), (.46, .06), (.27, .05), (.33, .24), (.15, .14), (.13, .30), (.07, .27), (0, .50)]; L = H + [(-x, y) for x, y in H[-2:0:-1]]; bm = bmesh.new(); bow = lambda x, y: .5 * x * x + .22 * y * y + .05 * math.sin(7 * x + 4 * y)
    for s_ in (0, .016):
        c = bm.verts.new((0, 0, s_)); R0 = [bm.verts.new((x * .5, y * .5, bow(x * .5, y * .5) - .012 * (i % 2) + s_)) for i, (x, y) in enumerate(L)]; R1 = [bm.verts.new((x, y, bow(x, y) + s_)) for x, y in L]; m = len(L)
        for i in range(m): bm.faces.new((c, R0[i], R0[(i + 1) % m])); bm.faces.new((R0[i], R1[i], R1[(i + 1) % m], R0[(i + 1) % m]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); k.finish(k._obj("p", bm), "leafr", Matrix(), 0, 0, "X")
    for x, y in ((0, .46), (.40, .05), (-.40, .05), (.31, -.17), (-.31, -.17)): pipe(k, [(0, -.24, bow(0, -.24) + .022), (x * .5, (y - .24) * .5 + .0, bow(x * .5, (y - .24) * .5) + .024), (x, y, bow(x, y) + .02)], lambda u: .014 * (1 - u) + .004, "leafv", seg=5)
    pipe(k, [(0, -.24, .03), (.02, -.42, .05), (.06, -.62, .12)], .014, "leafv", sub=3, seg=6)

# ---- what Max wears and what comes off him
def curl(q, r, turns, l, d):
    """one crinkled strand that runs l along d"""
    d = V(d).normalized(); s = d.orthogonal().normalized(); u = d.cross(s); a0 = q.random() * TAU; n = max(6, int(turns * 7)); return [tuple(d * l * i / n + (s * math.cos(a0 + turns * TAU * i / n) + u * math.sin(a0 + turns * TAU * i / n)) * r * min(1, i / 3)) for i in range(n + 1)]
@prop("af_wool_tuft")
def tuft(k):      # the blue wool the badge tears out with it: sits behind the pin (the badge's origin), strands to +Y and up; 1.5 wide
    q = random.Random(21); melt(k, [(q.uniform(-.5, .5), .22 + q.uniform(-.03, .07), .5 + q.uniform(-.14, .2), q.uniform(.05, .10)) for _ in range(40)], "wool3", vox=.03, it=2, tris=2600)
    for i in range(720):
        p = V((q.uniform(-.62, .62), .22 + q.uniform(-.08, .12), .5 + q.uniform(-.22, .28))); d = (p.x * .9 + q.gauss(0, .55), q.uniform(-.1, .9), q.uniform(-.8, 1.1)); pipe(k, curl(q, q.uniform(.010, .034), q.uniform(.5, 1.5), q.uniform(.14, .46), d), lambda u, w_=q.uniform(.006, .010): w_ * (1 - .6 * u), ("wool1", "zwool2", "zwool2", "wool3")[i % 4], T(*p), seg=3)
    for x, l, a in ((-.5, 1.05, -.3), (.1, 1.35, .1), (.46, .8, .5)): pipe(k, curl(q, .035, 4, l, (a, .3, -1)), .014, "zwool2", T(x, .25, .42), seg=6)                                                          # three long pulled threads
@prop("af_wool_tear")
def tear(k):      # the frayed hole left on the hoodie: flat on y = 0, front to -Y, 1.1 x .7
    q = random.Random(8); L = [(.46 * (1 + q.uniform(-.14, .14)) * math.cos(a), .26 * (1 + q.uniform(-.2, .2)) * math.sin(a)) for a in [i / 18 * TAU for i in range(18)]]; slab(k, L, .012, "wool3", UPR, .03, .004)
    for i, (x, z) in enumerate(L * 4): n_ = V((x / .46, 0, z / .26)).normalized(); pipe(k, curl(q, .018, q.uniform(.8, 2), q.uniform(.12, .32), (n_.x * (.6 if i % 2 else -.5) + q.gauss(0, .3), -.5, n_.z * (.6 if i % 2 else -.5) - .25)), .009, ("zwool2", "wool1")[i % 2], T(x, -.01, z), seg=5)
    for i in range(5): x = -.3 + i * .15; pipe(k, [(x, -.02, .2), (x + .02, -.035, 0), (x - .01, -.02, -.2)], .010, "wool1", seg=5)
@prop("af_hood_up")
def hoodup(k):    # Max's hood over his head: the head's middle at the origin, face to -Y; opening 1.5 x 1.5, peak at the back
    n, m = 80, 40; rows_o, rows_i = [], []; bm = bmesh.new()
    def skin(u, a, off):                                                                                # u 0 at the face edge, 1 at the back; a round the opening, 0 at the top
        r = (1 - u ** 2.6) ** .5; x = .98 * math.sin(a) * (r * .96 + .04); z = .93 * math.cos(a) * (r * .95 + .05); y = -.60 + 1.72 * u; top = max(0, math.cos(a)); z += .16 * top * (1 - (1 - u) ** 2) + .07; y -= .15 * top * (1 - u); low = max(0, -math.cos(a)) ** 2; z -= .30 * low * (1 - u * .6); x *= 1 + .12 * low
        f = (.15 * abs(math.sin(a * 2.5 + 5 * u + 1.2 * noise.noise(V((x, y, z))))) ** .5 - .10) * math.sin(math.pi * min(1, u * 1.04)) ** .6 * (.5 + .5 * max(0, .4 - math.cos(a))) + .05 * noise.noise(V((x * 1.7, y * 1.7, z * 1.7))); y -= .22 * max(0, u - .55) * (1 - .5 * top); z -= .30 * max(0, u - .35) ** 1.3; k_ = 1 + f - off; return V((x * k_, y, z * k_))
    for off, rows in ((0, rows_o), (.075, rows_i)):
        for i in range(m + 1): rows.append([bm.verts.new(skin(i / m * .985, j / n * TAU, off)) for j in range(n)])
        for a, b in zip(rows, rows[1:]): [bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j])) for j in range(n)]
        bm.faces.new(rows[-1])
    [bm.faces.new((rows_o[0][j], rows_o[0][(j + 1) % n], rows_i[0][(j + 1) % n], rows_i[0][j])) for j in range(n)]; fin(k, bm, "wool1", angle=180)
    E = [skin(0, j / 64 * TAU, .03) + V((0, -.02, 0)) for j in range(64)]; pipe(k, E, .062, "wool1", closed=True, seg=10); S2 = [skin(.085, j / 64 * TAU, -.012) for j in range(64)]; pipe(k, S2, .014, "wool3", closed=True, seg=6)      # rolled hem and its stitched line
    pipe(k, [skin(u / 20 * .97 + .01, 0, -.01) for u in range(21)], .022, "wool3", seg=6)                   # the seam over the top
    for s in (-1, 1): turn(k, [(.03, 0), (.06, 0), (.06, .03), (.03, .03)], "zsteel", T(s * .34, -.68, -.93) @ UPR, 14, .006, 1); pipe(k, [(s * .34, -.70, -.93), (s * .36, -.78, -1.15), (s * .33, -.76, -1.55)], .032, "cord", sub=5, seg=8); turn(k, [(.01, -.1), (.045, -.1), (.045, .06), (.01, .06)], "zsteel", T(s * .33, -.76, -1.6), 12, .01, 1)
@prop("af_school_pack", True)
def pack(k):      # Max's bag: the torso's middle at the origin, his front to -Y; "flap" is the loose strap end that swings
    cushion(k, (1.72, .82, 1.95), "packg", T(0, .98, .02), n=16, power=4.2, wrinkle=.05); cushion(k, (1.35, .36, .95), "packd", T(0, 1.42, -.38), n=14, power=4, wrinkle=.05); pipe(k, [(-.62, 1.28, .46), (-.3, 1.42, .52), (.3, 1.42, .52), (.62, 1.28, .46)], .035, "zsteel", sub=5, seg=8); pipe(k, [(-.5, 1.62, -.08), (.5, 1.62, -.08)], .028, "zsteel", seg=8); slab(k, [(-.05, 0), (.05, 0), (.035, -.24), (-.035, -.24)], .03, "packt", T(.42, 1.66, -.08) @ UPR, .02, .008)
    pipe(k, [(-.3, .82, .98), (-.24, .85, 1.28), (.24, .85, 1.28), (.3, .82, .98)], .055, "packt", sub=5, seg=8); cushion(k, (1.5, .9, .2), "packt", T(0, .97, -.93), n=12, power=4, wrinkle=.02)
    for s in (-1, 1): pipe(k, [(s * .72, .62, .78), (s * .74, .35, 1.06), (s * .76, -.15, 1.09), (s * .77, -.52, .96), (s * .78, -.57, .5), (s * .80, -.57, -.3), (s * .82, -.56, -.72), (s * .80, -.60, -.84)], .125, "packg", sub=6, seg=12, flat=.36); block(k, (.34, .07, .2), "rubberk", T(s * .80, -.60, -.34), .025)
    pipe(k, [(.80, -.62, -.36), (.84, -.66, -.7), (.80, -.64, -1.1)], .075, "packt", sub=4, seg=8, part="flap", flat=.3); puff(k, [(.2 * (1 if i % 2 == 0 else .45) * math.sin(i * math.pi / 5), .2 * (1 if i % 2 == 0 else .45) * math.cos(i * math.pi / 5)) for i in range(10)], .05, "booky", T(-.42, 1.58, -.3) @ R("Z", 180) @ UPR, None, 3)
    k.pivots = {"flap": {"at": [.80, -.62, -.36], "axis": [0, 1, 0]}}
@prop("af_dog_bed_cord")
def bedcord(k):   # the dog's bed for near shots: same size and place as af_dog_bed, ribbed cord, a fleece that has been slept on, his bone and a chewed corner
    f = lambda a: .46 - .17 * max(0, -math.sin(a)) ** 3; n = 432; E = lambda a, q=1.0: (1.52 * q * math.copysign(abs(math.cos(a)) ** .85, math.cos(a)), 1.25 * q * math.copysign(abs(math.sin(a)) ** .85, math.sin(a)))
    bm = bmesh.new(); rows = []
    for i in range(n):
        a = i / n * TAU; x, y = E(a); nx_ = V((x / 1.52 ** 2, y / 1.25 ** 2, 0)).normalized(); r = f(a); row = []
        for j in range(20): t = j / 20 * TAU; e_ = abs((a / TAU * 12) % 1 - .5) * 2; cr = 1.03 - .13 * e_ ** 9 * (1 if math.sin(t) > -.5 else .3) + .035 * e_ ** 3 * math.sin(t * 9 + a * 5) + .05 * noise.noise(V((x * 2, y * 2, t))) + .03 * noise.noise(V((x * 6, y * 6, t * 3))); row.append(bm.verts.new(V((x, y, r * .92)) + nx_ * math.cos(t) * r * .95 * cr + V((0, 0, 1)) * math.sin(t) * r * .92 * cr))
        rows.append(row)
    for a, b in zip(rows, rows[1:] + rows[:1]): [bm.faces.new((a[j], a[(j + 1) % 20], b[(j + 1) % 20], b[j])) for j in range(20)]
    fin(k, bm, "bedcord", angle=180); pipe(k, [(*E(i / 96 * TAU), f(i / 96 * TAU) * 1.91) for i in range(96)], .042, "bedcordd", closed=True, seg=8)
    q = random.Random(5); cushion(k, (2.7, 2.1, .5), "bedfleeced", T(0, 0, .30), n=16, power=3.2, sag=.1, wrinkle=.05)
    for _ in range(900): a, u = q.random() * TAU, math.sqrt(q.random()); x, y = E(a, .84 * u); ball(k, q.uniform(.07, .12), "bedfleece", T(x, y, .505 - .10 * (1 - u) + q.uniform(-.02, .02)), (1, 1, .7), 1)                                       # curly fleece
    M = T(-.95, -1.18, .0) @ R("Z", 20); melt(k, [(q.uniform(-.13, .13), q.uniform(-.35, -.18), .42 + q.uniform(-.1, .1), q.uniform(.06, .11)) for _ in range(12)], "bedfleece", M, vox=.03, it=2, tris=900)                          # stuffing out of a bitten seam
    slab(k, rect(.52, .34), .025, "bedfleece", T(0.55, -1.64, .30) @ R("Z", 12) @ R("X", 84), .06, .01); [ball(k, r_, "bedcordd", T(.55 + x, -1.668 + .2 * x, .28 + z), (1, .25, 1), 2) for x, z, r_ in ((0, -.03, .085), (-.1, .07, .036), (-.035, .11, .038), (.035, .11, .038), (.1, .07, .036))]


def main(names):
    for n in names:
        k = kit.Kit(seed=7)
        try: MAKE[n](k)
        except Exception as e: import traceback; print("[FAIL]", n, traceback.format_exc()[-500:]); continue
        out = ROOT / "library/props" / n; pts = n in PARTS; t, size = (kit.export_parts if pts else kit.export_roblox)(k, n, out); (out / ("preview_parts.png" if pts else "preview_rbx.png")).unlink(missing_ok=True); print(f"[af] {n}: {t} tris, size {size}", flush=True)
if __name__ == "__main__": main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else list(MAKE))
