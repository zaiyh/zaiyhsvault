"""Shared pieces for the snow-footprints sets (blocky, Roblox-style): snow ground and banks, the town's glowing
footprints, snowy blocky houses, pines, fences, signs, the sky and fog of each light. Used by snow_*.py."""
import bpy, math, random
from wkit import *

SNOW = mat("snow", hexc("#eef3fa"), 0.55, noise=0.08, bump=0.25)
SNOW_SH = mat("snow_shade", hexc("#d4def0"), 0.6, noise=0.06)
GLOW = "#5ab8ff"                               # a fresh print: bright blue; it greys over the night

def snow_ground(x, y, w, d, z=0.0):
    box("snow_ground", (w, d, 0.2), (x, y, z - 0.1), SNOW, bevel=0)

def bank(x, y, w, d, h, rng):
    """a blocky snow bank: a few stacked, slightly turned, soft-edged slabs"""
    h, d = h * 1.4, d * 1.3   # zaiyh: "not enough snow": banks are fuller
    for k in range(3):
        box("bank", (w * (1 - 0.22 * k), d * (1 - 0.2 * k), h / 3), (x + rng.uniform(-0.1, 0.1), y, h / 6 + k * h / 3),
            SNOW, rot=(0, 0, math.radians(rng.uniform(-4, 4))), bevel=min(h / 3, d) * 0.45)   # soft heaps; hard slabs read as steps

_PM = {}
def _print_mat(glow):
    """glow 1 = fresh blue, 0 = old grey (the glow tells the time)"""
    g = round(glow, 1)
    if g not in _PM:
        col = [a * g + b * (1 - g) for a, b in zip(hexc(GLOW), hexc("#8a96a4"))]
        _PM[g] = mat(f"print{g}", col, 0.5, emit=hexc(GLOW), strength=3.5 * g * g)
    return _PM[g]

def prints(path, stride=0.45, glow=1.0, star=True, light_every=0):
    """boot prints along a polyline [(x, y), ...], left/right alternating, `stride` metres apart. Star tread = a
    diamond and a cross pressed into the sole. light_every > 0 puts a faint blue light on every n-th print (night)."""
    pts, carry, n = [], 0.0, 0
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        L = math.hypot(x1 - x0, y1 - y0); t = carry
        while t < L:
            pts.append((x0 + (x1 - x0) * t / L, y0 + (y1 - y0) * t / L, math.atan2(y1 - y0, x1 - x0))); t += stride
        carry = t - L
    m, dent = _print_mat(glow), mat("dent", hexc("#c8d4e4"), 0.7)
    for i, (x, y, a) in enumerate(pts):
        s = 0.09 if i % 2 else -0.09; px, py = x - math.sin(a) * s, y + math.cos(a) * s; r = (0, 0, a - math.pi / 2)
        box("print_dent", (0.17, 0.3, 0.02), (px, py, 0.005), dent, rot=r, bevel=0.02)
        box("print", (0.13, 0.25, 0.012), (px, py, 0.012), m, rot=r, bevel=0.01)
        if star:
            for rz in (0, 45):
                box("tread", (0.07, 0.07, 0.01), (px, py, 0.02), dent, rot=(0, 0, a + math.radians(rz)), bevel=0)
        if light_every and glow > 0.3 and i % light_every == 0:
            light("print_glow", "POINT", (px, py, 0.15), hexc(GLOW), 6 * glow, 0.2)
        n += 1
    return n

def pine(x, y, h, rng, snowy=True):
    """blocky pine: stacked, shrinking square tiers turned 45 degrees, snow on each tier"""
    box("trunk", (0.3, 0.3, h * 0.25), (x, y, h * 0.125), mat("bark", hexc("#5a3e2a"), 0.8), bevel=0)
    green = mat("pine", hexc(rng.choice(("#2f5a3e", "#2a5038", "#35603f"))), 0.8)
    for k in range(4):
        w = h * (0.55 - 0.11 * k); z = h * (0.25 + 0.18 * k)
        box("tier", (w, w, h * 0.16), (x, y, z), green, rot=(0, 0, math.radians(45 + rng.uniform(-6, 6))), bevel=0.03)
        if snowy: box("tier_snow", (w * 0.8, w * 0.8, 0.07), (x, y, z + h * 0.08 + 0.03), SNOW, rot=(0, 0, math.radians(45)), bevel=0.03)

def fence(x0, x1, y, h=0.9, col="#6a4a34"):
    m = mat("fence", hexc(col), 0.8); n = int(abs(x1 - x0) / 0.35)
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n; box("picket", (0.12, 0.06, h), (x, y, h / 2), m, bevel=0.01)
        box("picket_snow", (0.14, 0.09, 0.05), (x, y, h + 0.02), SNOW, bevel=0.01)
    for z in (h * 0.3, h * 0.75):
        box("rail", (abs(x1 - x0), 0.05, 0.08), ((x0 + x1) / 2, y + 0.05, z), m, bevel=0)
        box("rail_snow", (abs(x1 - x0), 0.08, 0.04), ((x0 + x1) / 2, y + 0.05, z + 0.06), SNOW, bevel=0)
    box("fence_drift", (abs(x1 - x0), 0.6, 0.3), ((x0 + x1) / 2, y, 0.08), SNOW, bevel=0.1)

def sign(body, loc, w, h, board="#2a3a5a", ink="#f4ecd8", rot_z=0.0, size=None, lit=0.0):
    """a shop or building sign: a board with raised letters, facing -y (turned by rot_z)"""
    o = box("sign", (w, 0.08, h), loc, mat("signb", hexc(board), 0.6), rot=(0, 0, rot_z), bevel=0.02)
    ox, oy = math.sin(rot_z) * 0.06, -math.cos(rot_z) * 0.06   # out of the board's face
    text(body, (loc[0] + ox, loc[1] + oy, loc[2] - h * 0.22), size or h * 0.48,
         mat("ink", hexc(ink), 0.5, emit=hexc(ink) if lit else None, strength=lit), rot_z=rot_z, extrude=0.01)
    return o

def house(x, y, w, d, H, wall, rng, door="#3a5a8a", lit=0.6, rot_z=0.0, name="house", chimney=True, spill=18):
    """a snowy blocky house facing -y: plaster walls, a snow-loaded roof with icicles, sills, a door with a step"""
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    P = dict(parent=root)   # built around the origin, then the whole house is moved (children keep their offsets)
    box("hbody", (w, d, H), (0, 0, H / 2), mat("hw" + name, hexc(wall), 0.75), **P)   # clean paint; the stained plaster read as dirt
    lap = mat("hlap" + name, [c * 0.82 for c in hexc(wall)], 0.8)
    for k in range(int(H / 0.4)):   # painted clapboard siding: a shadow line every 0.4 m on the front and sides
        z = 0.3 + k * 0.4
        box("hlap", (w + 0.02, 0.03, 0.05), (0, -d / 2 - 0.01, z), lap, bevel=0, **P)
        for s in (-1, 1): box("hlap", (0.03, d + 0.02, 0.05), (s * (w / 2 + 0.01), 0, z), lap, bevel=0, **P)
    for s in (-1, 1): box("hcorner", (0.16, 0.16, H), (s * w / 2, -d / 2, H / 2), mat("hcorner", hexc("#f2efe6"), 0.6), bevel=0.01, **P)
    prism("hroof", w + 0.6, d + 0.6, 2.2, (0, 0, H), tmat("hr" + name, "roof_slates_02", 2.0), rot_z=math.radians(90), parent=root)
    prism("hroof_snow", w + 0.8, d + 0.8, 2.4, (0, 0, H + 0.22), SNOW, rot_z=math.radians(90), parent=root)   # a deep snow load
    for k in range(int(w / 1.2)):   # drifts piled against the front wall, lumpy, left clear at the door
        dx_ = -w / 2 + 0.6 + k * 1.2
        if abs(dx_ - (-w / 2 + 0.5 * w / max(1, int(w // 2.2)))) > 1.0:
            box("hdrift", (1.3, 0.7, rng.uniform(0.35, 0.6)), (dx_, -d / 2 - 0.3, 0.15), SNOW, rot=(math.radians(-8), 0, math.radians(rng.uniform(-5, 5))), bevel=0.12, **P)
    for s in (-1, 1): box("hdrift_side", (0.7, d, 0.45), (s * (w / 2 + 0.25), 0, 0.12), SNOW, rot=(0, math.radians(8 * s), 0), bevel=0.12, **P)
    ice = mat("ice", hexc("#cfe6ff"), 0.1)
    for k in range(int(w / 0.5)):
        L = rng.uniform(0.1, 0.45); box("icicle", (0.06, 0.06, L), (-w / 2 + 0.25 + k * 0.5, -d / 2 - 0.3, H - L / 2 + 0.05), ice, bevel=0.01, **P)
    if chimney:
        box("chim", (0.7, 0.7, 2.4), (w * 0.28, d * 0.15, H + 1.4), tmat("ch" + name, "old_stone_wall", 1.0), **P)
        box("chim_snow", (0.8, 0.8, 0.1), (w * 0.28, d * 0.15, H + 2.65), SNOW, **P)
    warm = mat("hwarm", hexc("#2a1a10"), 0.4, emit=hexc("#ffb560"), strength=2.5); dark = mat("hdark", hexc("#1e2430"), 0.2)
    white = mat("htrim", hexc("#f2efe6"), 0.5); glows = []
    for fl in range(max(1, int(H // 2.8))):
        for c in range(max(1, int(w // 2.2))):
            wx = -w / 2 + (c + 0.5) * w / max(1, int(w // 2.2)); wz = 1.5 + fl * 2.8
            if fl == 0 and c == 0: continue
            on = rng.random() < lit; box("hwin", (0.9, 0.12, 1.2), (wx, -d / 2 - 0.01, wz), warm if on else dark, bevel=0, **P)
            if on: glows.append((wx, wz))
            box("hframe", (1.1, 0.08, 1.4), (wx, -d / 2 + 0.02, wz), white, bevel=0, **P)
            box("hsill_snow", (1.2, 0.3, 0.1), (wx, -d / 2 - 0.12, wz - 0.72), SNOW, **P)
    dx = -w / 2 + 0.5 * w / max(1, int(w // 2.2))
    box("hdoor", (1.0, 0.14, 2.1), (dx, -d / 2 - 0.02, 1.05 + 0.3), mat("hd" + name, hexc(door), 0.5), bevel=0.02, **P)
    box("hknob", (0.08, 0.08, 0.08), (dx + 0.35, -d / 2 - 0.12, 1.35), mat("brass", hexc("#d0a848"), 0.3), **P)
    for k in range(2): box("hstep", (1.6, 0.45, 0.15), (dx, -d / 2 - 0.25 - 0.45 * (1 - k), 0.075 + 0.15 * k), SNOW_SH, **P)
    box("hporch_light", (0.15, 0.15, 0.22), (dx + 0.8, -d / 2 - 0.1, 2.6), mat("plamp", hexc("#fff0c0"), 0.3, emit=hexc("#ffd890"), strength=8), **P)
    root.location = (x, y, 0); root.rotation_euler = (0, 0, rot_z)
    c, s = math.cos(rot_z), math.sin(rot_z); fx, fy = dx, -d / 2 - 0.9
    for wx, wz in glows if spill else ():   # each lit window throws a warm pool onto the snow below it
        ly = -d / 2 - 0.7; light("spill", "POINT", (x + wx * c - ly * s, y + wx * s + ly * c, wz - 0.2), hexc("#ffb060"), spill, 0.4)
    light("porch_pool", "POINT", (x + (dx + 0.8) * c - (-d / 2 - 0.5) * s, y + (dx + 0.8) * s + (-d / 2 - 0.5) * c, 2.4), hexc("#ffcf88"), spill * 1.5, 0.2)
    return root, (x + fx * c - fy * s, y + fx * s + fy * c)   # world spot in front of the door

def sky(top, horizon, strength=1.0, mid=None):
    scn = bpy.context.scene; world = bpy.data.worlds.new("sky"); scn.world = world; world.use_nodes = True; wn = world.node_tree
    bg = wn.nodes["Background"]; tc = wn.nodes.new("ShaderNodeTexCoord"); sep = wn.nodes.new("ShaderNodeSeparateXYZ")
    ramp = wn.nodes.new("ShaderNodeValToRGB"); el = ramp.color_ramp.elements
    el[0].position = 0.0; el[0].color = list(hexc(horizon)) + [1]; el[1].position = 0.6; el[1].color = list(hexc(top)) + [1]
    if mid: m_ = el.new(0.14); m_.color = list(hexc(mid)) + [1]   # a band of colour just above the horizon
    wn.links.new(tc.outputs["Generated"], sep.inputs[0]); wn.links.new(sep.outputs["Z"], ramp.inputs["Fac"]); wn.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = strength

def fog(color, density, centre=(0, -10, 10), size=(120, 120, 30)):
    f = mat("fog", (1, 1, 1)); fn = f.node_tree; fn.nodes.remove(fn.nodes["Principled BSDF"])
    vol = fn.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = density; vol.inputs["Color"].default_value = list(hexc(color)) + [1]
    fn.links.new(vol.outputs["Volume"], fn.nodes["Material Output"].inputs["Volume"])
    bpy.ops.mesh.primitive_cube_add(size=1, location=centre); fb = bpy.context.object; fb.scale = size; fb.data.materials.append(f)

def flakes(x, y, w, d, h, n, rng):
    """falling snow caught mid-air: small bright flecks spread through the frame's depth"""
    m = mat("flake", hexc("#ffffff"), 0.4, emit=hexc("#eaf4ff"), strength=1.5)
    for _ in range(int(n * 2.5)):   # zaiyh: more snow falling
        box("flake", (0.035, 0.035, 0.035), (x + rng.uniform(-w / 2, w / 2), y + rng.uniform(-d / 2, d / 2), rng.uniform(0.2, h)), m, bevel=0)

def loaf(x, y, z, rot=0.0):
    """a blocky loaf of bread, golden crust, three scores on top"""
    crust, top = mat("crust", hexc("#c07a34"), 0.6), mat("crust_top", hexc("#d8964a"), 0.55)
    box("loaf", (0.34, 0.18, 0.13), (x, y, z + 0.065), crust, rot=(0, 0, rot), bevel=0.04)
    box("loaf_top", (0.3, 0.16, 0.05), (x, y, z + 0.14), top, rot=(0, 0, rot), bevel=0.025)
    for k in (-1, 0, 1): box("score", (0.02, 0.14, 0.01), (x + k * 0.08 * math.cos(rot), y + k * 0.08 * math.sin(rot), z + 0.165), mat("score", hexc("#f0d8a8"), 0.7), rot=(0, 0, rot + 0.3), bevel=0)

def _toward(col, haze, f): return [a * (1 - f) + b * f for a, b in zip(hexc(col), hexc(haze))]

def backdrop(haze, rng, centre=(0, 0), r0=40, lit=0.0, skip=()):
    """the rest of the town, fading into the haze, so no set ends in a void: a ring of plain snowy rooftops, a ring of
    pine silhouettes behind it and low snow hills at the back, each ring tinted further toward `haze` (the sky's horizon
    colour). Plain boxes, no windows except a few warm dots when `lit` > 0 (night). skip = [(a0, a1), ...] degree ranges
    to leave open (e.g. where an interior is built off to the side)."""
    cx, cy = centre
    def ok(a): return not any(a0 <= math.degrees(a) % 360 <= a1 for a0, a1 in skip)
    def ring(r, step):
        n = int(2 * math.pi * r / step); return [(2 * math.pi * (i + rng.uniform(-0.3, 0.3)) / n) for i in range(n)]
    snow1, snow2 = mat("bd_snow1", _toward("#eef3fa", haze, 0.45), 0.7), mat("bd_snow2", _toward("#eef3fa", haze, 0.7), 0.7)
    win = mat("bd_win", hexc("#2a1a10"), 0.4, emit=hexc("#ffb560"), strength=2.0)
    walls = [mat(f"bd_wall{i}", _toward(c, haze, 0.55), 0.8) for i, c in enumerate(("#d8a8a0", "#b8c8d8", "#e0c8a0", "#c8b0d8", "#a8c0a8", "#d8d0b0"))]
    for a in ring(r0, 7.5):                                   # rooftops
        if not ok(a): continue
        r = r0 + rng.uniform(0, 6); x, y = cx + math.cos(a) * r, cy + math.sin(a) * r; rz = a + math.pi / 2
        w, h = rng.uniform(5, 8), rng.uniform(4, 8.5)
        box("bd_house", (w, 5, h), (x, y, h / 2), rng.choice(walls), rot=(0, 0, rz), bevel=0)
        prism("bd_roof", w + 0.5, 5.5, 2.0, (x, y, h), snow1, rot_z=rz + math.pi / 2)
        if lit and rng.random() < lit:
            ox, oy = -math.cos(a) * 2.55, -math.sin(a) * 2.55   # on the face toward the centre
            box("bd_win", (0.8, 0.8, 0.9), (x + ox, y + oy, h * 0.55), win, rot=(0, 0, rz), bevel=0)
    pine_m = mat("bd_pine", _toward("#2f5a3e", haze, 0.72), 0.8)
    for a in ring(r0 + 16, 5.0):                              # pine silhouettes
        if not ok(a): continue
        r = r0 + 14 + rng.uniform(0, 6); x, y = cx + math.cos(a) * r, cy + math.sin(a) * r; h = rng.uniform(7, 13)
        for t in range(3):
            w = h * (0.5 - 0.13 * t); box("bd_pine", (w, w, h * 0.3), (x, y, h * (0.15 + 0.27 * t)), pine_m, rot=(0, 0, math.radians(45)), bevel=0)
    for a in ring(r0 + 32, 22.0):                             # low snow hills at the back
        if not ok(a): continue
        r = r0 + 32; x, y = cx + math.cos(a) * r, cy + math.sin(a) * r; h = rng.uniform(6, 14)
        box("bd_hill", (rng.uniform(26, 36), 14, h), (x, y, h / 2 - 1), snow2, rot=(0, 0, a + math.pi / 2), bevel=0.8)