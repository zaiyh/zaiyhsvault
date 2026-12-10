"""Ren's power breaks loose at the burning hut (royals script: "Dad's ring split in half. Everything went white. Not gray.
Not gold. White. The fire around me just went out."). Built by royals_hut.py in its rage variant (ROYALS_VARIANT=rage).
Style from the fight skill: flat cel shapes born at full size, a hot white core inside a soft glow, colour from the
story's logic (Ren's power is WHITE here for the first time; no gold, no gray)."""
import bpy, bmesh, math
from mathutils import Vector
import wkit as W
from wkit import hexc
import royals_world as RW
from royals_world import P, B, C, R

def glow(name, col, strength, alpha):
    """emission that fades to see-through: the soft halo round a hot core"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; N.remove(N["Principled BSDF"])
    em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = list(hexc(col)) + [1]; em.inputs["Strength"].default_value = strength
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); mx.inputs["Fac"].default_value = alpha
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], N["Material Output"].inputs["Surface"])
    try: m.surface_render_method = "BLENDED"
    except AttributeError: m.blend_method = "BLEND"
    return m

def _mat_obj(o, m): o.data.materials.clear(); o.data.materials.append(m); return o

def torus(loc, R_, r_, m, keep=None, rot=(0, 0, 0)):
    """a ring; keep=+1 / -1 keeps only that half (x > 0 or x < 0): Dad's ring, split"""
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r_, major_segments=40, minor_segments=10, location=loc, rotation=rot)
    o = bpy.context.object
    if keep:
        bm = bmesh.new(); bm.from_mesh(o.data)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.x * keep < -1e-4], context="VERTS"); bm.to_mesh(o.data); bm.free()
    return _mat_obj(o, m)

def point(o, d):
    """turn an object whose length runs along +z so it runs along d"""
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector(d)); return o

HEAD = {}   # filled by build(): Ren's head centre and one eye, in world space
KEEP, BLAST = set(), []   # BLAST: the big burst, shown only in the wide shots
AURA = []   # the flames round his body: dropped in the face close-ups (scream, eye)
WASH = []   # soft glows that turn a close-up into a white sheet: hidden for close shots

def build(renp, hut, ren, rng):
    x0, y0 = renp; HX, HY, W_, D_, H_ = hut
    HOT = P("#ffffff", emit="#ffffff", strength=3.5)                       # the core: pure white
    RIM = P("#e4ecff", emit="#e8f0ff", strength=1.2)                        # a cold white rim
    HALO, HALO2 = glow("rageHalo", "#eef3ff", 1.0, 0.3), glow("rageHalo2", "#ffffff", 0.8, 0.1)
    _s0 = set(bpy.data.objects)
    # the pillar: a white column from his feet into the sky, a wide soft glow round it
    z0 = 2.3                                                                # it bursts out of the top of his head's glow, never through him
    C(0.22, 80.0, (x0, y0, z0 + 40.0), HOT, verts=16); WASH.append(_mat_obj(C(0.7, 80.0, (x0, y0, z0 + 40.0), HOT, verts=20), HALO)); WASH.append(_mat_obj(C(1.6, 60.0, (x0, y0, z0 + 30.0), HOT, verts=24), HALO2))
    o = RW.cone(0.9, 1.2, (x0, y0, z0 - 0.1), HOT, verts=12, rot_z=0); o.rotation_euler = (R(180), 0, 0); _mat_obj(o, HALO)   # a flared foot where the pillar leaves him
    # shockwaves on the ground, the inner one hot, the outer ones fading; a soft dome of white over everything near
    for k, (rr, th, m) in enumerate(((1.4, 0.05, HOT), (3.2, 0.08, RIM), (6.0, 0.12, HALO), (9.5, 0.18, HALO2))):
        o = torus((x0, y0, 0.04 + k * 0.01), rr, th, m); o.scale = (1, 1, 0.35)
    # shards of light thrown out from him: flat cel spikes, born at full size, low and fanned like a blast
    for k in range(46):
        a = rng.uniform(0, 2 * math.pi); el = rng.uniform(-4, 38); L = rng.uniform(1.2, 4.5) * (1.3 if el < 12 else 1.0)
        if abs(math.atan2(math.sin(a - R(-57)), math.cos(a - R(-57)))) < 0.75 and el < 30: continue
        d = (math.cos(a) * math.cos(R(el)), math.sin(a) * math.cos(R(el)), math.sin(R(el)))
        base = Vector((x0, y0, 1.0)) + Vector(d) * rng.uniform(0.4, 0.9)
        o = RW.cone(rng.uniform(0.05, 0.12), L, tuple(base + Vector(d) * L / 2), HOT if k % 3 else RIM, verts=3, rot_z=0); point(o, d)
    _s1 = set(bpy.data.objects)
    # the aura round his body: white cel flames licking upward
    for k in range(18):
        a = k / 18 * 2 * math.pi + rng.uniform(-0.1, 0.1); rr = rng.uniform(0.36, 0.5); h = rng.uniform(0.6, 1.5)
        if math.sin(a) < -0.25: continue                                    # never in front of his face
        o = RW.cone(rng.uniform(0.06, 0.12), h, (x0 + math.cos(a) * rr, y0 + math.sin(a) * rr, rng.uniform(0.2, 1.3) + h / 2), HOT if k % 2 else RIM, verts=4, rot_z=rng.uniform(0, 90))
        o.rotation_euler = (math.sin(a) * R(-14), math.cos(a) * R(14), R(rng.uniform(0, 90))); AURA.append(o)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(x0, y0, 0.95), segments=24, ring_count=12); o = _mat_obj(bpy.context.object, glow("rageBody", "#eef3ff", 1.5, 0.1)); o.scale = (0.75, 0.75, 1.25); WASH.append(o)
    KEEP.update(set(bpy.data.objects) - _s1)
    # the ground cracks open under him, white light in the cracks
    for k in range(12):
        a = rng.uniform(0, 2 * math.pi); L = rng.uniform(0.8, 2.6); r0 = rng.uniform(0.2, 0.5)
        for j in range(3):
            t0 = r0 + L * j / 3; aj = a + rng.uniform(-0.18, 0.18)
            o = B((L / 3 * 1.1, 0.05 - j * 0.012, 0.015), (x0 + math.cos(aj) * (t0 + L / 6), y0 + math.sin(aj) * (t0 + L / 6), 0.012), HOT, rot=(0, 0, aj), bevel=0)
    _s2 = set(bpy.data.objects)
    # stones and mud lifted off the ground by the power, hanging round him
    STONE = [P(c, noise=0.35) for c in ("#6a665e", "#7a766e", "#4a3a2e")]
    for k in range(26):
        a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(0.8, 3.0); s = rng.uniform(0.05, 0.18)
        B((s, s * rng.uniform(0.7, 1.2), s * 0.8), (x0 + math.cos(a) * rr, y0 + math.sin(a) * rr, rng.uniform(0.3, 2.4)), rng.choice(STONE),
          rot=(R(rng.uniform(0, 90)), R(rng.uniform(0, 90)), R(rng.uniform(0, 90))), bevel=s * 0.2)
    # Dad's ring, split in half, the halves fallen apart at his feet, white light pouring out of the break
    METAL = P("#c8ccd4", rough=0.15)
    rx, ry = x0 + 0.2, y0 - 0.45
    torus((rx - 0.05, ry, 0.012), 0.045, 0.011, METAL, keep=-1, rot=(R(6), 0, R(30)))
    torus((rx + 0.07, ry + 0.02, 0.012), 0.045, 0.011, METAL, keep=1, rot=(R(-8), R(10), R(-15)))
    for s in (-1, 1): bpy.ops.mesh.primitive_uv_sphere_add(radius=0.016, location=(rx + 0.01 + s * 0.035, ry + 0.01, 0.014), segments=12, ring_count=6); _mat_obj(bpy.context.object, HOT)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, location=(rx + 0.01, ry + 0.01, 0.02), segments=16, ring_count=8); _mat_obj(bpy.context.object, HALO)
    for k in range(4):   # light leaking up out of the break
        o = B((0.003, 0.003, rng.uniform(0.04, 0.1)), (rx + 0.01 + rng.uniform(-0.03, 0.03), ry + 0.01 + rng.uniform(-0.03, 0.03), 0.1), HOT, bevel=0)
        o.rotation_euler = (R(rng.uniform(-25, 25)), R(rng.uniform(-25, 25)), 0)
    # the fire went out: the hut charred black, embers dying in the ruin, pale smoke blown back away from him
    CHAR = P("#1a1614", rough=1.0, noise=0.4)
    for k in range(40):
        B((rng.uniform(0.3, 1.2), rng.uniform(0.05, 0.12), rng.uniform(0.2, 0.9)), (HX + rng.uniform(-W_ / 2, W_ / 2), HY - D_ / 2 - 0.06, rng.uniform(0.2, H_)), CHAR, rot=(0, R(rng.uniform(-20, 20)), 0), bevel=0)
    EMB = P("#ff6a2a", emit="#ff5a1a", strength=3.0)
    for k in range(40):
        s = rng.uniform(0.03, 0.08); B((s, s, s), (HX + rng.uniform(-W_ / 2, W_ / 2), HY + rng.uniform(-D_ / 2, D_ / 2), rng.uniform(0.05, H_ + 0.3)), EMB, bevel=0)
    SMK = [P(c, rough=1.0) for c in ("#b8b4ae", "#a09c96", "#d0ccc6")]
    for k in range(30):   # thin wisps rising off the black timbers, bent away from the blast
        t = k / 29; sz = 0.25 + t * 0.9; px = HX + rng.uniform(-W_ / 2, W_ / 2); py = HY + rng.uniform(-D_ / 2, D_ / 2)
        B((sz, sz, sz), (px + t * 1.5 * (px - x0) / 4, py + t * 2.5, H_ * 0.6 + t * 6), rng.choice(SMK), rot=(R(rng.uniform(0, 45)), R(rng.uniform(0, 45)), R(rng.uniform(0, 90))), bevel=0.08 * sz)
    # glowing white eyes, under his fringe (as eye_glow in fight_test.py)
    if ren is not None:
        hd = next((c for c in ren.children_recursive if c.type == "MESH" and c.name.startswith("head")), None)
        if hd:
            bb = [Vector(v) for v in hd.bound_box]; lo = Vector((min(v.x for v in bb), min(v.y for v in bb), min(v.z for v in bb)))
            hi = Vector((max(v.x for v in bb), max(v.y for v in bb), max(v.z for v in bb))); sz = hi - lo; mid = (lo + hi) / 2
            EYE_H = glow("rageEyeHalo", "#ffffff", 1.0, 0.2)                    # a soft halo only: the face itself is white-eyed with a tiny red pupil
            bpy.context.view_layer.update(); mw = hd.matrix_world
            HEAD["c"] = mw @ mid; HEAD["eye"] = mw @ Vector((mid.x - 0.17 * sz.x, lo.y, mid.z + 0.1 * sz.z))   # for the close cameras
            for s in (-1, 1):
                at = (mid.x + s * 0.17 * sz.x, lo.y - 0.01 * sz.y, mid.z + 0.1 * sz.z)
                for m, rr in ((EYE_H, 0.16),):
                    bpy.ops.mesh.primitive_uv_sphere_add(radius=rr * sz.x, segments=12, ring_count=6, location=at)
                    o = bpy.context.object; o.scale = (1, 0.25, 0.7); _mat_obj(o, m); o.parent = hd
                # red glow on the eye (zaiyh): a red bloom round the pupil, a hot red point in it, and a red light trail
                # streaming back off the outer corner, anime-style
                for col, st, al, rr in (("#ff1a1a", 2.0, 0.45, 0.07), ("#ff2020", 1.0, 0.18, 0.13)):
                    bpy.ops.mesh.primitive_uv_sphere_add(radius=rr * sz.x, segments=12, ring_count=6, location=(at[0], at[1] - 0.004 * sz.y, at[2]))
                    o = bpy.context.object; o.scale = (1, 0.2, 0.75); _mat_obj(o, glow("rageEyeRed", col, st, al)); o.parent = hd
                bpy.ops.mesh.primitive_uv_sphere_add(radius=0.012 * sz.x, segments=8, ring_count=4, location=(at[0], at[1] - 0.01 * sz.y, at[2]))
                o = bpy.context.object; _mat_obj(o, P("#ff4040", emit="#ff3030", strength=8.0)); o.parent = hd
                for j in range(5):   # the trail: thin red streaks sweeping out and back from the eye's outer corner
                    L = (0.35 - j * 0.05) * sz.x; ox = at[0] + s * (0.08 * sz.x + L / 2)
                    o = B((L, 0.004 * sz.y, (0.018 - j * 0.003) * sz.z), (ox, at[1] + j * 0.015 * sz.y, at[2] + (j - 2) * 0.012 * sz.z), glow("rageEyeTrail", "#ff1a1a", 2.5 - j * 0.35, 0.8 - j * 0.12),
                          rot=(0, R(s * (8 + j * 5)), 0), bevel=0)
                    o.parent = hd
    KEEP.update(set(bpy.data.objects) - _s2)
    # ---- red in the white (zaiyh 2026-12-10: "a lot of vfx lighting that's white, some red in it")
    RED = P("#ff2a2a", emit="#ff1a1a", strength=3.0); RED_H = glow("rageRedHalo", "#ff2020", 1.2, 0.3); INK = P("#0a0a0c", rough=1.0)
    def tube(pts, r, m):
        for a, b in zip(pts, pts[1:]):
            d = b - a; o = C(r, d.length * 1.08, tuple((a + b) / 2), m, verts=6); point(o, d)
    def bolt(start, d, L, seed_k, ink=False):
        """lightning: jagged, a white-hot core in a fat red glow, sometimes a black streak (fight skill signature)"""
        d = Vector(d).normalized(); side = d.cross(Vector((0, 0, 1))); side = side.normalized() if side.length > 1e-3 else Vector((1, 0, 0)); up = d.cross(side)
        pts = [Vector(start)]; n = rng.randint(6, 10)
        for j in range(1, n + 1):
            t = j / n; jig = 0 if j == n else rng.uniform(-1, 1) * L * 0.09
            pts.append(Vector(start) + d * L * t + side * jig + up * rng.uniform(-1, 1) * L * 0.06)
        tube(pts, 0.012, HOT); tube(pts, 0.045, RED_H)
        if ink: tube([p + up * 0.03 for p in pts], 0.01, INK)
        for j in range(2, len(pts) - 1, 2):   # forks
            if rng.random() < 0.6:
                f_d = (d + side * rng.uniform(-0.9, 0.9) + up * rng.uniform(-0.5, 0.5)).normalized(); fL = L * rng.uniform(0.15, 0.3)
                fp = [pts[j], pts[j] + f_d * fL * 0.5 + side * rng.uniform(-0.05, 0.05), pts[j] + f_d * fL]
                tube(fp, 0.008, HOT); tube(fp, 0.03, RED_H)
    for k in range(16):   # bolts crackling off him, out and up
        a = rng.uniform(0, 2 * math.pi); el = rng.uniform(-10, 60)
        d = (math.cos(a) * math.cos(R(el)), math.sin(a) * math.cos(R(el)), math.sin(R(el)))
        bolt((x0 + d[0] * 0.3, y0 + d[1] * 0.3, rng.uniform(0.6, 1.6)), d, rng.uniform(1.5, 4.0), k, ink=(k % 4 == 0))
    for k in range(6):    # bolts running up the pillar
        bolt((x0 + rng.uniform(-0.3, 0.3), y0 + rng.uniform(-0.3, 0.3), 2.0 + k * 3.0), (rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3), 1), rng.uniform(3, 6), 100 + k)
    for k in range(3):    # bolts striking the ground round him
        a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(2.0, 4.0); gx, gy = x0 + math.cos(a) * rr, y0 + math.sin(a) * rr
        bolt((gx, gy, 6.0), (rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15), -1), 6.0, 200 + k)
        o = torus((gx, gy, 0.03), 0.4, 0.03, RED); o.scale = (1, 1, 0.4)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, location=(gx, gy, 0.05), segments=16, ring_count=8); _mat_obj(bpy.context.object, RED_H)
    for k in range(14):   # red rims on some shards
        a = rng.uniform(0, 2 * math.pi); el = rng.uniform(0, 30); L = rng.uniform(1.0, 3.2)
        d = (math.cos(a) * math.cos(R(el)), math.sin(a) * math.cos(R(el)), math.sin(R(el)))
        base = Vector((x0, y0, 1.0)) + Vector(d) * rng.uniform(0.5, 1.0)
        o = RW.cone(0.13, L, tuple(base + Vector(d) * L / 2), RED, verts=3, rot_z=0); point(o, d)
        o = RW.cone(0.06, L * 0.95, tuple(base + Vector(d) * L / 2), HOT, verts=3, rot_z=0); point(o, d)   # the white core inside it
    o = torus((x0, y0, 0.07), 4.6, 0.06, RED); o.scale = (1, 1, 0.35)                       # a red shockwave between the white ones
    o = torus((x0, y0, 0.06), 12.5, 0.2, RED_H); o.scale = (1, 1, 0.35)
    STAR_W, STAR_R = P("#ffffff", emit="#ffffff", strength=5.0), P("#ff3030", emit="#ff2020", strength=4.0)
    for k in range(60):   # sparks and four-point twinkles, mostly white, some red
        a = rng.uniform(0, 2 * math.pi); rr = rng.uniform(0.4, 4.0); z = rng.uniform(0.1, 4.0); m = STAR_R if k % 3 == 0 else STAR_W
        p = (x0 + math.cos(a) * rr, y0 + math.sin(a) * rr, z); s = rng.uniform(0.02, 0.05)
        if k % 4 == 0:
            for rot in ((0, 0, 0), (R(90), 0, 0), (0, R(90), 0)): B((s * 0.25, s * 0.25, s * 5), p, m, rot=rot, bevel=0)   # a twinkle: crossed spikes
        else: B((s, s, s), p, m, rot=(R(rng.uniform(0, 90)),) * 3, bevel=0)
    for k in range(10):   # red embers whirling up in a spiral round him
        t = k / 9; a = t * 4 * math.pi; rr = 0.6 + t * 1.2
        for j in range(3): B((0.03, 0.03, 0.03), (x0 + math.cos(a + j * 0.15) * rr, y0 + math.sin(a + j * 0.15) * rr, 0.3 + t * 3.0 + j * 0.05), RED, bevel=0)
    # light: everything near goes white, with red pulsing through it
    W.light("rageL", "POINT", (x0, y0, 1.4), hexc("#f4f8ff"), 3000, 0.4)
    W.light("rageL2", "POINT", (x0, y0 - 1.2, 0.4), hexc("#ffffff"), 1500, 0.2)
    for k in range(4):
        a = k * math.pi / 2 + 0.6; W.light("rageRed", "POINT", (x0 + math.cos(a) * 2.2, y0 + math.sin(a) * 2.2, rng.uniform(0.5, 2.5)), hexc("#ff2a2a"), 2500, 0.5)
    W.light("rageBlue", "POINT", (x0 - 1.4, y0 - 0.9, 1.6), hexc("#3a5aff"), 900, 0.3)   # the reference: the scream lit red on one side, blue on the other
    W.light("rageRim", "SPOT", (x0, y0 + 3.0, 3.0), hexc("#ff3030"), 4000, 0.3, rot=(R(-50), 0, R(180)))   # red rim light from behind
    BLAST[:] = [o for o in set(bpy.data.objects) - _s0 - KEEP if o.type != "LIGHT"]
