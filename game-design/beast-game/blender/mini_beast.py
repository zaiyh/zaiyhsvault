# The indoor beast (zaiyh 2026-12-18: "for the maps inside the buildings he shrinks down... a miniature monster of him,
# highly detailed"). Same creature as giant2.py (it reuses giant2's builders, colours and pivots), about 2.8 m tall,
# with close-up detail the big one never needed: rows of teeth and gums, jointed fingers with horn claws, toes,
# veins, stitched scars, finer skin pores, red eye glints in the sockets.
# Built at the big beast's size (so the textures bake with the same look), then every part is scaled by S about its
# own pivot, so walker_giant.verse drives it with the same numbers times S.
# Run: blender.exe -b -P mini_beast.py -- <out_dir> [--fast]
#   -> SM_MiniBeast_<Part>.fbx, T_MiniBeast_<Part>_C/_R/_N.png, mini_attach.json, renders r_*.png, MiniBeast_posed.glb
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "giant2.py"), encoding="utf-8").read()
exec(compile(src[:src.index("parts = [torso()")], "giant2.py", "exec"), globals())   # helpers, materials, sockets
import bpy, bmesh, json
from mathutils import Vector, Matrix, Euler, noise

OUT = os.path.abspath(OUT); os.makedirs(OUT, exist_ok=True)
TARGET_H = 2.8                      # standing height in metres (indoor doors are 3 x 6 m, storeys 7 m)
BIG_TEX = 512 if FAST else 2048     # head, torso, hands: seen up close in corridors
SMALL_TEX = 256 if FAST else 1024

# ---------------------------------------------------------------- finer versions of giant2's builders
def limb(bm, a, b, r0, r1, strands=11, knob=None, seed=0):
    """giant2.limb with more rings and sides (smooth up close) and knuckle-like knots on the strands."""
    a, b = Vector(a), Vector(b); d = b - a
    axis = d.normalized(); u = axis.orthogonal().normalized(); v = axis.cross(u)
    n = 30
    core = [a + d * (i / (n - 1)) for i in range(n)]
    bm_tube(bm, core, [r0 + (r1 - r0) * (i / (n - 1)) for i in range(n)], 12)
    rnd = random.Random(seed)
    for s in range(strands):
        ang0 = s * 2 * math.pi / strands + rnd.uniform(-0.2, 0.2)
        twist = rnd.uniform(0.6, 1.6) * (1 if s % 2 else -1)
        th = r0 * rnd.uniform(0.14, 0.28)
        pts, rads = [], []
        for i in range(n):
            t = i / (n - 1); ang = ang0 + twist * t * math.pi
            rr = (r0 + (r1 - r0) * t) * (1.0 + 0.25 * math.sin(t * 9 + s) + 0.15 * noise.noise(Vector((s, t * 6, 0))))
            pts.append(a + d * t + rr * (math.cos(ang) * u + math.sin(ang) * v))
            rads.append(th * (0.6 + 0.6 * math.sin(math.pi * t)) * (1.0 + 0.35 * max(0.0, math.sin(t * 23 + s * 2)) ** 6))
        bm_tube(bm, pts, rads, 6)
    if knob:
        bm_ellipsoid(bm, b, (knob, knob, knob), 24, 14)

def veins(bm, a, b, r0, r1, count, seed):
    """Thin raised veins wandering along a limb, on top of the tendon strands."""
    a, b = Vector(a), Vector(b); d = b - a
    axis = d.normalized(); u = axis.orthogonal().normalized(); v = axis.cross(u)
    rnd = random.Random(seed)
    for k in range(count):
        ang0 = rnd.uniform(0, 2 * math.pi); t0, t1 = rnd.uniform(0.0, 0.3), rnd.uniform(0.7, 1.0)
        pts, rads = [], []
        for i in range(30):
            t = t0 + (t1 - t0) * i / 29
            ang = ang0 + 0.9 * math.sin(t * 7 + k) + 0.4 * noise.noise(Vector((k * 3.1, t * 5, 1)))
            rr = (r0 + (r1 - r0) * t) * 1.32
            pts.append(a + d * t + rr * (math.cos(ang) * u + math.sin(ang) * v))
            rads.append(0.022 * (0.5 + 0.5 * math.sin(math.pi * i / 29)) + 0.004)
        bm_tube(bm, pts, rads, 6)

def on_ellipsoid(c, r, theta, phi, lift=1.02):
    return Vector(c) + Vector((r[0] * math.cos(phi) * math.cos(theta), r[1] * math.cos(phi) * math.sin(theta), r[2] * math.sin(phi))) * lift

def scar(bm, c, r, th0, th1, ph0, ph1, seed, width=0.035):
    """A healed gash: a raised ridge across a surface with stitch marks across it."""
    rnd = random.Random(seed); pts = []
    for i in range(24):
        t = i / 23
        pts.append(on_ellipsoid(c, r, th0 + (th1 - th0) * t + 0.03 * math.sin(t * 17 + seed), ph0 + (ph1 - ph0) * t, 1.015))
    bm_tube(bm, pts, [width * (0.4 + 0.6 * math.sin(math.pi * i / 23)) for i in range(24)], 8)
    for i in range(2, 22, 3):                                          # stitches
        p = pts[i]; tng = (pts[i + 1] - pts[i - 1]).normalized(); nrm = (p - Vector(c)).normalized()
        side = tng.cross(nrm).normalized() * rnd.uniform(0.07, 0.1)
        bm_tube(bm, [p - side + nrm * 0.01, p + nrm * 0.03, p + side + nrm * 0.01], [0.009, 0.011, 0.009], 5)

def claw_horn(bm, base, dirv, L, r=0.07):
    """A hooked claw: thick at the root, curling down to a needle point."""
    base, dirv = Vector(base), Vector(dirv).normalized()
    pts = [base + dirv * L * t + Vector((0, 0, -0.55 * L * t * t)) for t in (0, .2, .4, .6, .8, 1)]
    bm_tube(bm, pts, [r, r * 0.9, r * 0.7, r * 0.45, r * 0.22, 0.002], 8)

def fingers(bm, base, toward, n, seg, spread, seed, claw_len, r=0.07):
    """Jointed fingers: 3 bony segments with knuckle knobs, then a horn claw. Returns the claw bases (for horn)."""
    rnd = random.Random(seed); toward = Vector(toward).normalized(); side = Vector((-toward.y, toward.x, 0)); tips = []
    for k in range(n):
        ang = math.radians(-spread / 2 + spread * k / max(1, n - 1))
        dirv = (toward * math.cos(ang) + side * math.sin(ang)).normalized()
        p = Vector(base); curl = 0.0
        for s in range(3):
            curl += 0.35
            dv = (dirv * math.cos(curl) + Vector((0, 0, -math.sin(curl)))).normalized()
            L = seg * rnd.uniform(0.9, 1.1) * (1.0 - 0.18 * s)
            q = p + dv * L
            bm_tube(bm, [p, q], [r * (1 - 0.15 * s), r * (0.85 - 0.15 * s)], 10)
            bm_ellipsoid(bm, q, (r * 1.05, r * 1.05, r * 1.05), 10, 6)
            p = q
        tips.append((p, (dirv * math.cos(curl) + Vector((0, 0, -math.sin(curl)))).normalized(), claw_len * rnd.uniform(0.85, 1.15)))
    return tips

# ---------------------------------------------------------------- the parts (each: body mesh + vein/scar mesh + horn mesh)
def part_objs(name):
    return {k: (new_obj(name if k == "bone" else name + "_" + k), bmesh.new()) for k in ("bone", "vein", "scar", "horn")}

def finish(objs, jit=(0.02, 3.0), rot=None):
    out = []
    for k, (o, bm) in objs.items():
        if rot is not None:
            bmesh.ops.rotate(bm, cent=Vector((0, 0, 0)), matrix=rot, verts=bm.verts)
        bm.to_mesh(o.data); bm.free()
        if k == "bone":
            jitter(o, *jit)
        out.append((k, o))
    return out

def torso_m():
    P = part_objs("SM_MiniBeast_Torso"); bm = P["bone"][1]
    bm_ellipsoid(bm, (0, 0, 0), (1.75, 0.95, 0.8), 40, 22)
    bm_ellipsoid(bm, (-1.6, 0, 0.15), (0.9, 0.75, 0.62), 32, 18)
    for i in range(9):
        x = -1.0 + i * 0.32; ry = 1.0 - abs(i - 4) * 0.04
        pts = [Vector((x, 0, 0.75))] + [Vector((x + 0.05 * math.sin(k / 12 * math.pi * 0.95), ry * math.sin(k / 12 * math.pi * 0.95), 0.78 * math.cos(k / 12 * math.pi * 0.95))) for k in range(1, 13)]
        rads = [0.07 * (1 + 0.25 * math.sin(j * 1.7)) for j in range(len(pts))]
        bm_tube(bm, pts, rads, 10); bm_tube(bm, [Vector((p.x, -p.y, p.z)) for p in pts], rads, 10)
    spine = [Vector((-2.4 + i * 0.2, 0, 0.82 + 0.12 * math.sin(i * 0.36))) for i in range(23)]
    for i, p in enumerate(spine):
        bm_ellipsoid(bm, p, (0.11, 0.1, 0.09), 12, 8)
        if i % 2 == 0:
            bm_tube(bm, [p, p + Vector((-0.06, 0, 0.18)), p + Vector((-0.12, 0, 0.36))], [0.07, 0.04, 0.004], 8)
    for s in range(18):
        y = -0.85 + s * 0.1
        pts = [Vector((-2.2 + t * 4.0, y * (1 - 0.3 * math.sin(t * math.pi)), 0.55 + 0.25 * math.sin(t * math.pi))) for t in [i / 23 for i in range(24)]]
        bm_tube(bm, pts, [0.03 + 0.018 * math.sin(i * 0.9 + s) for i in range(24)], 6)
    for p in ((0.9, 0.75, -0.05), (0.9, -0.75, -0.05), (-0.6, 0.85, -0.1), (-0.6, -0.85, -0.1), (-1.5, 0.75, 0.0), (-1.5, -0.75, 0.0)):
        bm_ellipsoid(bm, p, (0.42, 0.38, 0.38), 20, 12)
    vb = P["vein"][1]; rnd = random.Random(61)
    for k in range(16):                                            # veins over the belly and flanks
        th0 = rnd.uniform(0, 2 * math.pi); ph0 = rnd.uniform(-0.9, 0.2)
        pts = [on_ellipsoid((0, 0, 0), (1.75, 0.95, 0.8), th0 + 0.6 * t + 0.15 * math.sin(t * 9 + k), ph0 + 0.7 * t, 1.03) for t in [i / 19 for i in range(20)]]
        bm_tube(vb, pts, [0.026 * (0.4 + 0.6 * math.sin(math.pi * i / 19)) + 0.005 for i in range(20)], 6)
    sb = P["scar"][1]
    scar(sb, (0, 0, 0), (1.75, 0.95, 0.8), 0.4, 1.1, -0.5, 0.3, 71, 0.04)       # across the left flank
    scar(sb, (0, 0, 0), (1.75, 0.95, 0.8), -1.4, -0.7, -0.2, -0.7, 72, 0.035)   # right ribs
    scar(sb, (-1.6, 0, 0.15), (0.9, 0.75, 0.62), 2.0, 2.8, 0.1, 0.6, 73, 0.03)  # haunch
    return finish(P, (0.03, 3.0), TORSO_PITCH)

def head_m():
    P = part_objs("SM_MiniBeast_Head"); bm = P["bone"][1]
    top = Vector((NECK * 0.8, 0, NECK * 0.6))
    limb(bm, (0, 0, 0), top, 0.22, 0.17, strands=11, seed=11)
    c = top + Vector((0.3, 0, 0.55))
    bm_ellipsoid(bm, c, (0.62, 0.6, 0.78), 40, 26)
    for y in (0.42, -0.42):
        bm_ellipsoid(bm, c + Vector((0.38, y, -0.28)), (0.26, 0.14, 0.15), 20, 12)
        bm_tube(bm, [c + Vector((0.05, y, -0.4)), c + Vector((0.3, y * 0.95, -0.8)), c + Vector((0.45, y * 0.85, -1.15))], [0.09, 0.08, 0.07], 12)
        bm_ellipsoid(bm, c + Vector((0.5, y * 0.62, 0.2)), (0.12, 0.1, 0.06), 12, 8)            # brow bosses over each socket
    bm_tube(bm, [c + Vector((0.5 - 0.12 * abs(t), t * 0.5, 0.24 + 0.06 * (1 - abs(t)))) for t in [i / 8 - 1 for i in range(17)]], [0.09] * 17, 12)
    bm_ellipsoid(bm, c + Vector((0.4, 0, -0.42)), (0.33, 0.43, 0.22), 32, 18)
    bm_ellipsoid(bm, c + Vector((0.38, 0, -1.18)), (0.3, 0.42, 0.11), 32, 14)
    for k in range(7):                                                                      # cranium ridges (suture lines)
        a = math.radians(-60 + k * 20)
        bm_tube(bm, [on_ellipsoid(c, (0.62, 0.6, 0.78), a, math.radians(p), 1.0) for p in range(10, 85, 8)], [0.022] * 10, 6)
    rnd = random.Random(12)
    for k in range(11):                                                                     # giant2's long fangs, kept
        a = math.radians(-80 + k * 16)
        base = c + Vector((0.42 + 0.3 * math.cos(a), 0.41 * math.sin(a), -0.58))
        L = rnd.uniform(0.2, 0.8) * (1.25 if k in (2, 8) else 1.0)
        lean = Vector((rnd.uniform(-0.05, 0.12), rnd.uniform(-0.08, 0.08), 0))
        bm_tube(bm, [base, base + lean * 0.4 + Vector((0, 0, -L * 0.55)), base + lean + Vector((0, 0, -L))], [rnd.uniform(0.04, 0.07), 0.035, 0.003], 8)
        lb = c + Vector((0.4 + 0.27 * math.cos(a), 0.39 * math.sin(a), -1.1))
        L = rnd.uniform(0.12, 0.5)
        bm_tube(bm, [lb, lb + Vector((0.02, 0, L * 0.55)), lb + Vector((0.05, 0, L))], [0.045, 0.03, 0.003], 8)
    for k in range(26):                                                                     # rows of small teeth between the fangs
        a = math.radians(-85 + k * 6.8)
        b = c + Vector((0.41 + 0.31 * math.cos(a), 0.42 * math.sin(a), -0.6)); L = rnd.uniform(0.07, 0.16)
        bm_tube(bm, [b, b + Vector((0.01, 0, -L * 0.6)), b + Vector((0.02, 0, -L))], [0.026, 0.016, 0.002], 6)
        b = c + Vector((0.39 + 0.28 * math.cos(a), 0.4 * math.sin(a), -1.08)); L = rnd.uniform(0.06, 0.13)
        bm_tube(bm, [b, b + Vector((0.01, 0, L * 0.6)), b + Vector((0.02, 0, L))], [0.024, 0.015, 0.002], 6)
    vb = P["vein"][1]
    for y in (1, -1):                                                                       # gums along both jaws
        bm_tube(vb, [c + Vector((0.41 + 0.33 * math.cos(math.radians(a)), y * 0.43 * abs(math.sin(math.radians(a))), -0.56)) for a in range(0, 91, 6)], [0.035] * 16, 8)
        bm_tube(vb, [c + Vector((0.39 + 0.3 * math.cos(math.radians(a)), y * 0.42 * abs(math.sin(math.radians(a))), -1.1)) for a in range(0, 91, 6)], [0.03] * 16, 8)
    veins(vb, (0, 0, 0), top, 0.22, 0.17, 5, 81)                                            # neck veins
    for k, th in enumerate((2.3, 2.7, -2.4)):                                               # temple veins
        bm_tube(vb, [on_ellipsoid(c, (0.62, 0.6, 0.78), th + 0.2 * math.sin(t * 6), -0.2 + 0.9 * t, 1.02) for t in [i / 15 for i in range(16)]],
                [0.018 * (0.5 + 0.5 * math.sin(math.pi * i / 15)) + 0.004 for i in range(16)], 6)
    scar(P["scar"][1], c, (0.62, 0.6, 0.78), 0.9, 1.5, 0.75, -0.1, 91, 0.03)               # a claw mark down the left of the skull
    scar(P["scar"][1], c, (0.62, 0.6, 0.78), -2.6, -2.0, 0.9, 0.3, 92, 0.025)
    out = finish(P, (0.012, 5.0))
    bm = bmesh.new()                                                                        # unbaked slots: dark sockets/throat, red eyes
    for y in (0.26, -0.26):
        bm_ellipsoid(bm, c + Vector((0.43, y, 0.0)), (0.17, 0.2, 0.26), 20, 12)
    bm_ellipsoid(bm, c + Vector((0.66, 0, -0.22)), (0.05, 0.11, 0.1), 12, 8)
    bm_ellipsoid(bm, c + Vector((0.2, 0, -0.82)), (0.33, 0.35, 0.3), 20, 12)
    dark = new_obj("dark"); bm.to_mesh(dark.data); bm.free()
    bm = bmesh.new()
    for y in (0.24, -0.24):
        bm_ellipsoid(bm, c + Vector((0.575, y, 0.0)), (0.03, 0.042, 0.05), 14, 10)       # a glint deep in the socket
    eye = new_obj("eye"); bm.to_mesh(eye.data); bm.free()
    return out, dark, eye

def thigh_m():
    P = part_objs("SM_MiniBeast_Thigh")
    limb(P["bone"][1], (0, 0, 0), (THIGH, 0, 0), 0.22, 0.15, strands=10, knob=0.25, seed=21)
    veins(P["vein"][1], (0, 0, 0), (THIGH, 0, 0), 0.22, 0.15, 3, 22)
    scar(P["scar"][1], (THIGH * 0.5, 0, 0), (THIGH * 0.5, 0.26, 0.26), 1.2, 1.9, -0.3, 0.6, 23, 0.03)
    return finish(P)

def shin_m():
    P = part_objs("SM_MiniBeast_Shin"); foot = Vector((0, 0, -SHIN + 0.3))
    limb(P["bone"][1], (0, 0, 0), foot, 0.17, 0.07, strands=9, seed=31)
    veins(P["vein"][1], (0, 0, 0), foot, 0.17, 0.07, 3, 32)
    bm_ellipsoid(P["bone"][1], foot + Vector((0.05, 0, 0.02)), (0.16, 0.13, 0.08), 16, 10)          # heel pad
    for p, d, L in fingers(P["bone"][1], foot + Vector((0.08, 0, 0)), (1, 0, 0), 4, 0.2, 80, 33, 0.35, 0.06):
        claw_horn(P["horn"][1], p, d, L, 0.05)
    return finish(P, (0.015, 3.0))

def uparm_m():
    P = part_objs("SM_MiniBeast_UpperArm")
    limb(P["bone"][1], (0, 0, 0), (UPARM, 0, 0), 0.2, 0.13, strands=9, knob=0.22, seed=41)
    veins(P["vein"][1], (0, 0, 0), (UPARM, 0, 0), 0.2, 0.13, 3, 42)
    return finish(P)

def forearm_m():
    P = part_objs("SM_MiniBeast_Forearm"); wrist = Vector((0, 0, -FOREARM + 0.45))
    limb(P["bone"][1], (0, 0, 0), wrist, 0.15, 0.07, strands=8, seed=51)
    veins(P["vein"][1], (0, 0, 0), wrist, 0.15, 0.07, 5, 52)
    bm_ellipsoid(P["bone"][1], (0.1, 0, -FOREARM + 0.42), (0.24, 0.19, 0.11), 20, 12)                # palm
    for p, d, L in fingers(P["bone"][1], (0.22, 0, -FOREARM + 0.4), (1, 0, 0), 5, 0.26, 85, 53, 0.55, 0.055):
        claw_horn(P["horn"][1], p, d, L, 0.05)
    p, d, L = fingers(P["bone"][1], (0.05, 0.17, -FOREARM + 0.42), (0.3, 1, 0), 1, 0.2, 0, 54, 0.4, 0.05)[0]   # thumb
    claw_horn(P["horn"][1], p, d, L, 0.045)
    scar(P["scar"][1], (0, 0, -FOREARM * 0.5), (0.2, 0.2, FOREARM * 0.45), 0.3, 1.0, 0.5, -0.4, 55, 0.025)
    return finish(P, (0.015, 3.0))

# ---------------------------------------------------------------- materials: one procedural source per layer, baked into one texture set
def proc(name, lo, hi, rough=(0.25, 0.6), crack=True):
    m = proc_material(name); N = m.node_tree.nodes; Ls = m.node_tree.links
    ramp = [n for n in N if n.bl_idname == "ShaderNodeValToRGB"][0]
    ramp.color_ramp.elements[0].color = lo + (1,); ramp.color_ramp.elements[1].color = hi + (1,)
    rr = [n for n in N if n.bl_idname == "ShaderNodeMapRange"][0]
    rr.inputs["To Min"].default_value, rr.inputs["To Max"].default_value = rough
    if not crack:
        [n for n in N if n.bl_idname == "ShaderNodeMath" and n.operation == "LESS_THAN"][0].inputs[1].default_value = 0.0
    pores = N.new("ShaderNodeTexNoise"); pores.inputs["Scale"].default_value = 70.0; pores.inputs["Detail"].default_value = 4   # skin pores
    Ls.new([n for n in N if n.bl_idname == "ShaderNodeTexCoord"][0].outputs["Object"], pores.inputs["Vector"])
    add = [n for n in N if n.bl_idname == "ShaderNodeMath" and n.operation == "ADD"][0]
    add2 = N.new("ShaderNodeMath"); add2.operation = "MULTIPLY_ADD"; add2.inputs[1].default_value = 0.5
    Ls.new(pores.outputs["Fac"], add2.inputs[0]); Ls.new(add.outputs[0], add2.inputs[2])
    bump = [n for n in N if n.bl_idname == "ShaderNodeBump"][0]; Ls.new(add2.outputs[0], bump.inputs["Height"])
    return m

LAYERS = {"bone": ((0.30, 0.34, 0.40), (0.70, 0.73, 0.78), (0.25, 0.6), True),     # giant2's exact bone colours
          "vein": ((0.16, 0.07, 0.11), (0.34, 0.13, 0.19), (0.2, 0.4), False),      # dark purple-red
          "scar": ((0.46, 0.38, 0.41), (0.66, 0.55, 0.58), (0.35, 0.6), False),     # pale healed pink
          "horn": ((0.05, 0.045, 0.04), (0.20, 0.17, 0.14), (0.15, 0.35), True)}    # claws
EYE = bpy.data.materials.new("M_MiniBeast_Eye"); EYE.use_nodes = True
b = EYE.node_tree.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (0.5, 0.0, 0.0, 1)
b.inputs["Emission Color"].default_value = (1.0, 0.0, 0.0, 1); b.inputs["Emission Strength"].default_value = 3.0

def merge(layers):
    """Join a part's layer meshes into one object, one material slot per layer, ready to bake."""
    o = dict(layers)["bone"]
    for k, x in layers:
        x.data.materials.append(proc("src_%s_%s" % (o.name, k), *LAYERS[k]))
    others = [x for k, x in layers if k != "bone" and len(x.data.polygons)]
    for k, x in layers:
        if k != "bone" and not len(x.data.polygons):
            bpy.data.objects.remove(x)
    select_only(o)
    for x in others:
        x.select_set(True)
    bpy.ops.object.join()
    return o

def bake(o, size):
    part = o.name.replace("SM_MiniBeast_", "")
    select_only(o)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.003)
    bpy.ops.object.mode_set(mode="OBJECT")
    for p in o.data.polygons:
        p.use_smooth = True
    imgs = {}
    for key, btype, cs in (("C", "DIFFUSE", "sRGB"), ("AO", "AO", "Non-Color"), ("R", "ROUGHNESS", "Non-Color"), ("N", "NORMAL", "Non-Color")):
        img = bpy.data.images.new("T_MiniBeast_%s_%s" % (part, key), size, size); img.colorspace_settings.name = cs
        nodes = []
        for m in o.data.materials:
            nd = m.node_tree.nodes.new("ShaderNodeTexImage"); nd.image = img; m.node_tree.nodes.active = nd; nodes.append((m, nd))
        if btype == "DIFFUSE":
            bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"}, margin=8)
        else:
            bpy.ops.object.bake(type=btype, margin=8)
        for m, nd in nodes:
            m.node_tree.nodes.remove(nd)
        imgs[key] = img
    c = list(imgs["C"].pixels); ao = list(imgs["AO"].pixels)
    for i in range(0, len(c), 4):
        k = 0.35 + 0.65 * ao[i]; c[i] *= k; c[i + 1] *= k; c[i + 2] *= k
    imgs["C"].pixels = c
    for key in ("C", "R", "N"):
        imgs[key].filepath_raw = os.path.join(OUT, imgs[key].name + ".png"); imgs[key].file_format = "PNG"; imgs[key].save()
    m = bpy.data.materials.new("M_MiniBeast_" + part); m.use_nodes = True
    nt = m.node_tree; bs = nt.nodes["Principled BSDF"]
    def tex(key):
        n = nt.nodes.new("ShaderNodeTexImage"); n.image = imgs[key]; return n
    nt.links.new(tex("C").outputs["Color"], bs.inputs["Base Color"])
    nt.links.new(tex("R").outputs["Color"], bs.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tex("N").outputs["Color"], nm.inputs["Color"])
    nt.links.new(nm.outputs["Normal"], bs.inputs["Normal"])
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons:
        p.material_index = 0

# ---------------------------------------------------------------- build, bake, shrink, export
built = {"Torso": torso_m(), "Thigh": thigh_m(), "Shin": shin_m(), "UpperArm": uparm_m(), "Forearm": forearm_m()}
hl, dark, eye = head_m(); built["Head"] = hl
P = {k: merge(v) for k, v in built.items()}
for k, o in P.items():
    bake(o, BIG_TEX if k in ("Head", "Torso", "Forearm") else SMALL_TEX)
dark.data.materials.append(DARK); eye.data.materials.append(EYE)
select_only(P["Head"]); dark.select_set(True); eye.select_set(True); bpy.ops.object.join()
for p in P["Head"].data.polygons:
    p.use_smooth = True

# height of the big beast standing as Verse stands him (body at 4.2 m, head tipped 12 deg) -> scale S
hd = P["Head"]; hd.location = Vector((0, 0, 4.2)) + SOCKETS["neck"]; hd.rotation_euler = (0, math.radians(12), 0)
bpy.context.view_layer.update()
H = max((hd.matrix_world @ v.co).z for v in hd.data.vertices)
S = TARGET_H / H
hd.location = (0, 0, 0); hd.rotation_euler = (0, 0, 0)
print("BIG_HEIGHT", round(H, 3), "SCALE", round(S, 4))
tris = 0
for k, o in P.items():
    o.data.transform(Matrix.Scale(S, 4))
    select_only(o)
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, o.name + ".fbx"), use_selection=True, apply_unit_scale=True,
                             apply_scale_options="FBX_SCALE_UNITS", axis_forward="X", axis_up="Z", bake_space_transform=True,
                             object_types={"MESH"}, mesh_smooth_type="FACE", add_leaf_bones=False, path_mode="COPY", embed_textures=True)
    t = sum(len(p.vertices) - 2 for p in o.data.polygons); tris += t * (4 if k in ("Thigh", "Shin") else 2 if k in ("UpperArm", "Forearm") else 1)
    print("PART", o.name, "tris", t)
print("WHOLE_BEAST_TRIS", tris)
json.dump({"units": "m", "scale": S, "height": TARGET_H, "body_z": 4.2 * S, "thigh": THIGH * S, "shin": SHIN * S, "uparm": UPARM * S,
           "forearm": FOREARM * S, "sockets": {k: [round(x * S, 4) for x in v] for k, v in SOCKETS.items()}},
          open(os.path.join(OUT, "mini_attach.json"), "w"), indent=1)

# ---------------------------------------------------------------- pictures: studio turnaround, head close-up, size line-up
def pose(parts, s, at, yaw_deg=0.0, coll=None):
    """Linked copies posed like the Verse walker stands him: body at 4.2*s, legs planted, arms hanging."""
    R = Matrix.Rotation(math.radians(yaw_deg), 3, "Z"); at = Vector(at); made = []
    def put(src, loc, rot):
        c = src.copy(); c.data = src.data; c.hide_render = False; sc.collection.objects.link(c)
        c.location = at + R @ loc; c.rotation_euler = (Matrix.Rotation(math.radians(yaw_deg), 4, "Z") @ rot.to_matrix().to_4x4()).to_euler(); made.append(c)
    up = Vector((0, 0, 4.2 * s))
    put(parts["Torso"], up, Matrix.Identity(3).to_euler())
    put(parts["Head"], up + SOCKETS["neck"] * s, Euler((0, math.radians(12), 0)))
    for keys, upper, lower, Lu, Ll in ((("leg_fl", 70), ("leg_fr", -70), ("leg_bl", 125), ("leg_br", -125)), "Thigh", "Shin", THIGH, SHIN), \
                                       ((("arm_l", 40), ("arm_r", -40)), "UpperArm", "Forearm", UPARM, FOREARM):
        for k, yw in keys:
            hip = up + SOCKETS[k] * s
            lift = math.asin(max(-0.95, min(0.95, ((Ll - 0.3) * s - hip.z) / (Lu * s))))
            put(parts[upper], hip, Euler((0, -lift, math.radians(yw))))
            put(parts[lower], hip + Matrix.Rotation(math.radians(yw), 3, "Z") @ Matrix.Rotation(-lift, 3, "Y") @ Vector((Lu * s, 0, 0)), Euler((0, 0, math.radians(yw))))
    return made

for o in P.values():
    o.hide_render = True
mini = pose(P, S, (0, 0, 0))                       # the parts are shrunk by S, so the joint offsets are too

w = bpy.data.worlds.new("Studio"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.035, 0.037, 0.045, 1)
def light(name, kind, energy, loc, color=(1, 1, 1), size=2.0):
    L = bpy.data.lights.new(name, kind); L.energy = energy; L.color = color
    if kind == "AREA":
        L.size = size
    o = bpy.data.objects.new(name, L); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector((0, 0, 1.4)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o
light("Key", "AREA", 900, (5, 4, 5), (1.0, 0.95, 0.9), 3)
light("Fill", "AREA", 250, (4, -5, 2.5), (0.7, 0.8, 1.0), 4)
light("Rim", "AREA", 700, (-5, 0, 5), (0.6, 0.7, 1.0), 3)
bpy.ops.mesh.primitive_plane_add(size=60); floor = bpy.context.object
fm = bpy.data.materials.new("Floor"); fm.use_nodes = True; fm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.05, 0.05, 0.055, 1)
floor.data.materials.append(fm)
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam
sc.render.resolution_x, sc.render.resolution_y = 1280, 960
sc.cycles.samples = 16 if FAST else 64
def shot(name, loc, look, lens=40, ortho=None):
    cam.location = loc; cam.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cam.data.type = "ORTHO" if ortho else "PERSP"
    if ortho:
        cam.data.ortho_scale = ortho
    cam.data.lens = lens
    sc.render.filepath = os.path.join(OUT, "r_%s.png" % name); bpy.ops.render.render(write_still=True)
mid = (0.3, 0, 1.3)
shot("front", (7.5, 0, 1.6), mid)
shot("side", (0.3, 7.5, 1.5), mid)
shot("three_quarter", (5.5, 5.0, 2.2), mid)
hz = max((o.matrix_world @ v.co).z for o in mini if "Head" in o.data.name for v in o.data.vertices)
hx = [o for o in mini if "Head" in o.data.name][0]
hc = sum(((hx.matrix_world @ v.co) for v in hx.data.vertices), Vector()) / len(hx.data.vertices)
shot("head", hc + Vector((1.3, 0.75, 0.15)), hc + Vector((0.1, 0, -0.05)), 50)

# size line-up: player (1.8 m), the indoor doorway (3 x 6 m opening in a 7 m wall), mini beast, big beast
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "mini_beast.blend"))
BIG = {}
for k in P:
    bpy.ops.import_scene.fbx(filepath=os.path.join(HERE, "out2", "SM_Beast_%s.fbx" % k), axis_forward="X", axis_up="Z")
    BIG[k] = bpy.context.selected_objects[0]; BIG[k].location = (0, 0, 0); BIG[k].rotation_euler = (0, 0, 0); BIG[k].hide_render = True
    BIG[k].data.transform(Matrix.Rotation(math.pi / 2, 4, "Z"))          # the FBX comes back turned a quarter (measured on the line-up)
for o in mini:
    o.location.y -= 4.0
pose(BIG, 1.0, (0, 9.0, 0))
gm = bpy.data.materials.new("Grey"); gm.use_nodes = True; gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.35, 0.33, 0.3, 1)
def box(c, s, m=gm):
    bpy.ops.mesh.primitive_cube_add(location=c); o = bpy.context.object; o.scale = (s[0] / 2, s[1] / 2, s[2] / 2); o.data.materials.append(m)
pm = bpy.data.materials.new("Player"); pm.use_nodes = True; pm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.1, 0.35, 0.8, 1)
py = -9.5                                            # a blocky 1.8 m player
box((0, py, 0.42), (0.25, 0.5, 0.84), pm); box((0, py, 1.17), (0.3, 0.55, 0.66), pm); box((0, py, 1.65), (0.3, 0.3, 0.3), pm)
for dy in (-0.36, 0.36):
    box((0, py + dy, 1.2), (0.18, 0.18, 0.62), pm)
dy0 = -13.5                                          # doorway: wall 7 m tall, opening 3 wide x 6 tall
box((0, dy0 - 2.25, 3.5), (0.2, 1.5, 7.0)); box((0, dy0 + 2.25, 3.5), (0.2, 1.5, 7.0)); box((0, dy0, 6.5), (0.2, 3.0, 1.0))
for L in [o for o in bpy.data.objects if o.type == "LIGHT"]:
    L.location *= 2.5; L.data.energy *= 4
sc.render.resolution_x, sc.render.resolution_y = 1920, 820
shot("lineup", (40, -2.5, 4.2), (0, -2.5, 4.2), ortho=30.0)

# a posed, textured GLB of the mini beast to open on any PC (Windows 3D Viewer, Blender)
bpy.ops.object.select_all(action="DESELECT")
for o in mini:
    o.select_set(True)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "MiniBeast_posed.glb"), use_selection=True, export_image_format="JPEG", export_apply=True)
print("MINI_OK", OUT, "S", S)
