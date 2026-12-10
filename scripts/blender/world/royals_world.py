"""The royals world map: one shared outdoor world that every royals exterior set builds on (zaiyh, 2026-12-09:
"make them big, like it's a whole world"). Places are seen from each other:
  academy castle   courtyard centre (0, 0), walls x +-21, y +-22; keep on the north side, bell tower NW (-30, 34)
  gray streets     the Ordinaries' district, downhill south (y -95 .. -175); Ren's hut at HUT (-34, -172)
  city road        from the gray streets up the east side (x ~ 60) to the royal gate (60, 190)
  royal city       on a raised plateau north-east (y 190 .. 330, z = CITY_Z), gold roofs, lit windows
  palace           (110, 300) on top of the city, a glass crown with THE CRYSTAL glowing in it: the landmark
  mountains        a ring at 600-900 m
Use from a set script:  import royals_world as RW; RW.build(look="day", academy="full", gray="far", city="far", snow=True)
"full" builds a district with street-level detail, "far" as skyline only, None leaves it out.
Metres; R6 cast is 1.46 m tall. Front faces -y unless turned."""
import bpy, math, os, random
import wkit as W
from wkit import hexc

R = math.radians
CITY_Z = 24.0                          # the royal plateau stands over everyone else
PALACE = (110.0, 300.0)
CRYSTAL = (110.0, 300.0, CITY_Z + 70.0)   # the crystal inside the palace crown (on its plinth: royals_palace.py)
PEOPLE = os.environ.get("ROYALS_PEOPLE", "1") == "1"   # sets place preview people; the storyboard turns this off
CRACKED = False                         # set True before build() for the scenes after Ren touched it
HUT = (-34.0, -172.0)
GATE = (60.0, 190.0)

_M = {}
def P(h, emit=None, strength=0.0, rough=0.6, noise=0.0):
    k = (h, emit, strength, rough, noise)
    if k not in _M: _M[k] = W.mat("p" + h, hexc(h), rough, emit=hexc(emit) if emit else None, strength=strength, noise=noise, bump=0.2 if noise else 0)
    return _M[k]
_T = {}
def T(tex, size=2.0, tint=None, amt=0.6):
    k = (tex, size, tint, amt)
    if k not in _T: _T[k] = W.tmat(tex + (tint or ""), tex, size, tint=hexc(tint) if tint else None, tint_amt=amt)
    return _T[k]
# fast primitives: bmesh + data API, no bpy.ops (ops slow down as a big world fills the scene)
import bmesh
_MESH = {}
def _obj(me, loc, rot, m):
    o = bpy.data.objects.new("w", me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    if m and not me.materials: me.materials.append(m)
    elif m and me.materials[0] is not m: o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = m
    return o
def _cube_mesh(size, bevel):
    k = ("c", tuple(round(s, 3) for s in size), bevel)
    if k not in _MESH:
        me = bpy.data.meshes.new("box"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=size, verts=bm.verts)
        if bevel: bmesh.ops.bevel(bm, geom=list(bm.edges), offset=min(bevel, min(size) * 0.45), segments=2, affect="EDGES", profile=0.5)
        bm.to_mesh(me); bm.free(); _MESH[k] = me
    return _MESH[k]
def _cone_mesh(r1, r2, h, verts):
    k = ("k", round(r1, 3), round(r2, 3), round(h, 3), verts)
    if k not in _MESH:
        me = bpy.data.meshes.new("cone"); bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r1, radius2=r2, depth=h)
        bm.to_mesh(me); bm.free(); _MESH[k] = me
    return _MESH[k]
def B(size, loc, m, rot=(0, 0, 0), bevel=0.03): return _obj(_cube_mesh(size, bevel), loc, rot, m)
def C(r, h, loc, m, rot=(0, 0, 0), verts=16): return _obj(_cone_mesh(r, r, h, verts), loc, rot, m)
def cone(r, h, loc, m, verts=4, rot_z=45.0, r2=0.0): return _obj(_cone_mesh(r, r2, h, verts), loc, (0, 0, R(rot_z)), m)

# ------------------------------------------------------------------ palette
GOLD = lambda: P("#d9a93c", rough=0.3)
GOLD_D = lambda: P("#9a6a1c", rough=0.4)
WHITE_STONE = lambda: T("white_sandstone_bricks", 2.2, "#f2ead8", 0.5)
TRIM = lambda: P("#f3ecdc", rough=0.5)
SLATE = lambda: T("roof_slates_02", 1.6, "#34508c", 0.75)
WIN_GOLD = lambda: P("#3a2410", emit="#ffc461", strength=4.0)
WIN_DARK = lambda: P("#1c2230", rough=0.2)
GRAY_WALL = lambda: T("peeling_painted_wall", 2.5, "#9a9890", 0.6)
GRAY_WOOD = lambda: T("distressed_painted_planks", 1.6, "#7d7a72", 0.6)
MUD = lambda: P("#5a4a3a", rough=0.95, noise=0.35)

# ------------------------------------------------------------------ pieces
def arch_window(x, y, z, w, h, m, frame=None, face="y", depth=0.25):
    """a round-topped window: box + half cylinder on top; face 'y' = in an x-running wall, 'x' = in a y-running wall"""
    if face == "y":
        B((w, depth, h), (x, y, z), m, bevel=0); C(w / 2, depth, (x, y, z + h / 2), m, rot=(R(90), 0, 0), verts=16)
        if frame: B((w + 0.3, depth * 0.6, 0.18), (x, y - 0.05, z - h / 2 - 0.05), frame)
    else:
        B((depth, w, h), (x, y, z), m, bevel=0); C(w / 2, depth, (x, y, z + h / 2), m, rot=(0, R(90), 0), verts=16)
        if frame: B((depth * 0.6, w + 0.3, 0.18), (x - 0.05, y, z - h / 2 - 0.05), frame)

def merlons_x(x0, x1, y, z, m, d=1.2, step=2.0):
    x = x0 + 0.6
    while x < x1 - 0.4: B((1.0, d, 1.0), (x, y, z + 0.5), m); x += step
def merlons_y(y0, y1, x, z, m, d=1.2, step=2.0):
    y = y0 + 0.6
    while y < y1 - 0.4: B((d, 1.0, 1.0), (x, y, z + 0.5), m); y += step

def turn_since(before, x, y, rz):
    """turn everything built since `before` (a set of scene objects) by rz about (x, y): build a prop facing -y, then aim it"""
    root = bpy.data.objects.new("grp", None); bpy.context.scene.collection.objects.link(root); root.location = (x, y, 0)
    bpy.context.view_layer.update()
    for o in [o for o in bpy.context.scene.objects if o not in before and o is not root and o.parent is None]:
        W._link_parent(o, root)
    root.rotation_euler = (0, 0, rz); return root

def RW_finial(x, y, z):
    C(0.08, 0.9, (x, y, z + 0.45), GOLD(), verts=8); cone(0.22, 0.5, (x, y, z + 1.05), GOLD(), verts=8, rot_z=0)

def round_tower(x, y, r, h, wall, roof, z0=0.0, roof_h=None, windows=True, flag=True, lit=0.5, rng=None):
    rng = rng or random.Random(int(x * 7 + y))
    C(r, h, (x, y, z0 + h / 2), wall, verts=24)
    C(r + 0.35, 0.6, (x, y, z0 + h - 0.3), TRIM(), verts=24)                      # cornice ring
    cone(r + 0.7, roof_h or r * 2.4, (x, y, z0 + h + (roof_h or r * 2.4) / 2), roof, verts=24, rot_z=0)
    C(0.08, 3.0, (x, y, z0 + h + (roof_h or r * 2.4) + 1.2), GOLD_D(), verts=8)
    if flag: B((1.6, 0.05, 1.0), (x + 0.8, y, z0 + h + (roof_h or r * 2.4) + 2.1), P("#f4efe4"), bevel=0)
    if windows:
        for k in range(int(h // 4.5)):
            a = rng.uniform(0, 2 * math.pi); zz = z0 + 3 + k * 4.2
            px, py = x + math.cos(a) * (r - 0.05), y + math.sin(a) * (r - 0.05)
            o = B((0.7, 0.3, 1.4), (px, py, zz), WIN_GOLD() if rng.random() < lit else WIN_DARK(), bevel=0)
            o.rotation_euler = (0, 0, a + R(90))

def house(x, y, w, d, h, wall, roof, rot_z=0.0, lit=0.5, rng=None, poor=False, chimney=True, door="#5a3a28", z=0.0):
    """a blocky town house with a gable roof, framed windows, a door and a chimney; front faces -y before rot_z"""
    rng = rng or random.Random(int(x * 13 + y * 7))
    root = bpy.data.objects.new("house", None); bpy.context.scene.collection.objects.link(root)
    parts = []
    parts.append(B((w, d, h), (0, 0, h / 2), wall, bevel=0.04))
    rf = W.prism("roof", d + 0.9, w + 0.8, h * 0.45 + 1.0, (0, 0, h), roof, rot_z=R(90)); parts.append(rf)   # prism ridge runs along its local y: turned to run along x
    if poor and rng.random() < 0.5:                                              # patched roof boards
        parts.append(B((1.2, 0.9, 0.1), (rng.uniform(-w / 4, w / 4), -d / 4, h + 0.6), P("#6b5a44"), rot=(R(-28), 0, 0)))
    floors = max(1, int(h // 3)); cols = max(1, int(w // 2.2))
    for fl in range(floors):
        for c in range(cols):
            wx = -w / 2 + (c + 0.5) * w / cols; wz = 1.7 + fl * 3.0
            if fl == 0 and c == cols // 2:
                parts.append(B((1.0, 0.2, 2.0), (wx, -d / 2, 1.0), P(door, rough=0.5), bevel=0.02)); continue
            if poor and rng.random() < 0.3:                                      # boarded window
                parts.append(B((1.0, 0.12, 1.2), (wx, -d / 2 - 0.02, wz), P("#6e5e48", noise=0.3), bevel=0))
                for k in (-1, 1): parts.append(B((1.2, 0.06, 0.14), (wx, -d / 2 - 0.1, wz + k * 0.25), P("#8a7458"), rot=(0, R(k * 12), 0), bevel=0))
                continue
            parts.append(B((0.9, 0.12, 1.2), (wx, -d / 2 - 0.01, wz), WIN_GOLD() if rng.random() < lit else WIN_DARK(), bevel=0))
            parts.append(B((1.1, 0.2, 0.12), (wx, -d / 2 - 0.08, wz - 0.66), TRIM() if not poor else P("#8a8478")))
            if not poor: parts.append(B((0.08, 0.14, 1.3), (wx, -d / 2 - 0.06, wz), P("#5a3a28"), bevel=0))   # mullion
    if chimney: parts.append(B((0.7, 0.7, 2.0), (w * 0.3, d * 0.15, h + 1.4), P("#6a5a50", noise=0.3)))
    for p_ in parts: p_.parent = root
    root.location = (x, y, z); root.rotation_euler = (0, 0, rot_z)
    return root

def tree(x, y, h=6.0, z=0.0, rot=0.0):
    """real trees, as in the reference (nature is not blocky)"""
    return W.model("tree_small_02", (x, y, z), rot_z=rot, height=h, real=True)

def lamp(x, y, z=0.0, h=4.0, real=True, warm=True):
    o = W.model("street_lamp_01", (x, y, z), height=h, real=real)
    if warm: W.light("lampL", "POINT", (x, y, z + h - 0.4), hexc("#ffc070"), 120, 0.3)
    return o

def banner(x, y, z, w, h, rot_z=0.0, col="#f4efe4", trim="#d9a93c", crest=True):
    """white-and-gold royal banner with a gold sun crest, hanging flat (front -y before rot_z)"""
    root = bpy.data.objects.new("banner", None); bpy.context.scene.collection.objects.link(root)
    ps = [B((w, 0.06, h), (0, 0, 0), P(col, rough=0.7), bevel=0),
          B((w + 0.1, 0.08, 0.14), (0, 0, h / 2), GOLD(), bevel=0)]
    for s in (-1, 1): ps.append(B((0.12, 0.08, h), (s * w / 2, -0.01, 0), P(trim, rough=0.4), bevel=0))
    bpy.ops.mesh.primitive_cone_add(vertices=3, radius1=w / 2, depth=0.06, location=(0, 0, -h / 2 - w / 4), rotation=(R(90), R(180), 0))
    tip = bpy.context.object; tip.scale = (1, 0.5, 1); tip.data.materials.append(P(col, rough=0.7)); ps.append(tip)
    if crest: ps += sun_crest(0, -0.06, h * 0.12, w * 0.28)
    for p_ in ps: p_.parent = root
    root.location = (x, y, z); root.rotation_euler = (0, 0, rot_z); return root

def sun_crest(x, y, z, r, rot=(R(90), 0, 0)):
    """the royal crest: a gold sun, disc with 12 rays (faces -y)"""
    ps = [C(r * 0.5, 0.05, (x, y, z), GOLD(), rot=rot, verts=24)]
    for k in range(12):
        a = k * math.pi / 6
        ps.append(B((r * 0.16, 0.04, r * 0.5), (x + math.cos(a) * r * 0.72, y, z + math.sin(a) * r * 0.72), GOLD(), rot=(0, -a + R(90), 0), bevel=0))
    return ps

# ------------------------------------------------------------------ the land and sky
def ground(snow):
    grass = P("#e9eef4", noise=0.12, rough=0.85) if snow else P("#6f8a4a", noise=0.3, rough=0.9)
    bpy.ops.mesh.primitive_plane_add(size=2400, location=(0, 0, -0.02)); o = bpy.context.object; o.data.materials.append(grass)
    # the royal plateau: a raised block of land the city stands on, cliff faces of pale rock
    B((300, 200, CITY_Z), (110, 290, CITY_Z / 2 - 0.02), T("old_stone_wall", 4.0, "#c8bca8", 0.5), bevel=0.4)
    B((304, 204, 0.4), (110, 290, CITY_Z), grass, bevel=0)
    rng = random.Random(9)
    for k in range(60):   # rolling hills so the horizon is not a ruler line
        a, d = rng.uniform(0, 2 * math.pi), rng.uniform(260, 520)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(math.cos(a) * d, math.sin(a) * d, -2), segments=16, ring_count=8)
        o = bpy.context.object; o.scale = (rng.uniform(30, 70), rng.uniform(20, 50), rng.uniform(6, 16)); o.data.materials.append(grass)
    rock = P("#8a8f9c", noise=0.3); cap = P("#f4f6fa", rough=0.7)
    for k in range(34):   # the mountain ring, snow caps
        a = k / 34 * 2 * math.pi + rng.uniform(-0.05, 0.05); d = rng.uniform(650, 900); h = rng.uniform(120, 260)
        cone(rng.uniform(110, 190), h, (math.cos(a) * d, math.sin(a) * d, h / 2 - 5), rock, verts=6, rot_z=rng.uniform(0, 60))
        cone(rng.uniform(110, 190) * 0.34, h * 0.34, (math.cos(a) * d, math.sin(a) * d, h * 0.83 - 5), cap, verts=6, rot_z=rng.uniform(0, 60))
    # far forests (real trees are too heavy out here: dark cones)
    pine = P("#2e4a36", noise=0.2)
    for k in range(220):
        a, d = rng.uniform(0, 2 * math.pi), rng.uniform(200, 420)
        x, y = math.cos(a) * d, math.sin(a) * d
        if 20 < x < 220 and 160 < y < 420: continue   # not on the royal plateau
        h = rng.uniform(8, 16); cone(h * 0.32, h, (x, y, h / 2), pine, verts=6, rot_z=0)

LOOKS = {   # sky gradient bottom -> top, sun colour, energy, elevation, azimuth, fill
    "day":      ("#d6e6f6", "#4f8ad6", "#fff0d6", 4.6, 40, -35, "#a8c0ff", 0.7),
    "sunset":   ("#ffa060", "#4a5aa0", "#ff9050", 3.4, 9, 250, "#7a7ab8", 0.55),
    "overcast": ("#b8bcc2", "#8e949c", "#d8dce2", 1.4, 60, -20, "#a8b0bc", 1.0),
    "night":    ("#1a2040", "#05070f", "#8aa0ff", 0.25, 40, 160, "#3a4a80", 0.35),
    "dusk":     ("#e07a4a", "#2a2850", "#ff7a3a", 1.6, 5, 250, "#5a5a9a", 0.5),
}
def sky(look):
    lo, hi, sun_c, en, el, az, fill_c, fill_e = LOOKS[look]
    scn = bpy.context.scene; world = bpy.data.worlds.new(look); scn.world = world; world.use_nodes = True; wn = world.node_tree
    bg = wn.nodes["Background"]; tc = wn.nodes.new("ShaderNodeTexCoord"); sep = wn.nodes.new("ShaderNodeSeparateXYZ")
    ramp = wn.nodes.new("ShaderNodeValToRGB"); el_ = ramp.color_ramp.elements
    el_[0].position = 0.0; el_[0].color = list(hexc(lo)) + [1]; el_[1].position = 0.45; el_[1].color = list(hexc(hi)) + [1]
    wn.links.new(tc.outputs["Generated"], sep.inputs[0]); wn.links.new(sep.outputs["Z"], ramp.inputs["Fac"]); wn.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 1.0
    sun = W.light("sun", "SUN", (0, 0, 50), hexc(sun_c), en, rot=(R(90 - el), 0, R(az))); sun.data.angle = R(3)
    f = W.light("fill", "SUN", (0, 0, 50), hexc(fill_c), fill_e, rot=(R(55), 0, R(az + 160))); f.data.use_shadow = False
    # distance haze: a thin volume, so the city and mountains fade into the sky colour
    fog = W.mat("haze", (1, 1, 1)); fn = fog.node_tree; fn.nodes.remove(fn.nodes["Principled BSDF"])
    vol = fn.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = 0.0005 if look != "night" else 0.0004
    vol.inputs["Color"].default_value = list(hexc(lo)) + [1]; fn.links.new(vol.outputs["Volume"], fn.nodes["Material Output"].inputs["Volume"])
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 100, 60)); hz = bpy.context.object; hz.name = "haze"; hz.scale = (1100, 1100, 140); hz.data.materials.append(fog)
    if look in ("sunset", "dusk"):   # the sun itself, low in the west where its light comes from, with a halo
        th, az_ = R(90 - el), R(az); d_ = (math.sin(az_) * math.sin(th), -math.cos(az_) * math.sin(th), math.cos(th))
        sp = tuple(v * 950 for v in d_)
        disc = C(34, 1, sp, P("#ffd890", emit="#ffd890", strength=14), verts=48); disc.rotation_euler = (th, 0, az_)   # disc axis along d_, facing the world
        halo = C(110, 1, tuple(v * 960 for v in d_), P("#ff9a50", emit="#ff9a50", strength=2.2), verts=48); halo.rotation_euler = disc.rotation_euler
    if look == "night":   # a moon and stars
        C(14, 1, (-300, 700, 260), P("#f4f0e0", emit="#f4f0e0", strength=6), rot=(R(80), 0, 0), verts=32)
        rng = random.Random(3); st = P("#ffffff", emit="#ffffff", strength=12)
        for k in range(260):
            a, e = rng.uniform(0, 2 * math.pi), rng.uniform(R(12), R(70)); d = 1000
            B((1.6, 1.6, 1.6), (math.cos(a) * math.cos(e) * d, math.sin(a) * math.cos(e) * d, math.sin(e) * d), st, bevel=0)
    return sun

# ------------------------------------------------------------------ the academy castle (outside shell; the courtyard set dresses the inside)
CX, CY, WH = 21.0, 22.0, 9.0
def academy(detail="full", snow=False):
    rng = random.Random(21); wall = WHITE_STONE(); roof = GOLD()
    for s in (-1, 1):   # curtain walls with walkways and merlons on both faces
        B((1.8, 2 * CY, WH), (s * CX, 0, WH / 2), wall, bevel=0.06)
        merlons_y(-CY, CY, s * (CX + 0.4), WH, wall, d=1.0); merlons_y(-CY, CY, s * (CX - 0.6), WH, wall, d=0.4, step=4.0)
        B((0.6, 2 * CY, 0.4), (s * (CX + 0.95), 0, WH - 0.4), TRIM(), bevel=0)
    B((2 * CX, 1.8, WH), (0, -CY, WH / 2), wall, bevel=0.06); merlons_x(-CX, CX, -CY - 0.4, WH, wall, d=1.0)
    # the gatehouse (south) with a portcullis arch and two drum towers
    B((10, 4, WH + 5), (0, -CY, (WH + 5) / 2), wall, bevel=0.08); merlons_x(-5, 5, -CY - 2.1, WH + 5, wall, d=0.9)
    B((4.6, 4.4, 5.2), (0, -CY, 2.6), P("#1a1612"), bevel=0); C(2.3, 4.4, (0, -CY, 5.2), P("#1a1612"), rot=(R(90), 0, 0), verts=20)
    for k in range(7): B((0.12, 0.3, 6.6), (-1.9 + k * 0.63, -CY - 1.9, 3.8), P("#3a3330"), bevel=0)   # portcullis half up
    banner(0, -CY - 2.15, WH + 1.6, 3.0, 4.6)
    for s in (-1, 1): round_tower(s * 6.2, -CY - 0.8, 2.6, WH + 7, wall, roof, roof_h=7)
    # corner towers, taller and round with gold cones
    for sx in (-1, 1):
        for sy in (-1, 1): round_tower(sx * CX, sy * CY, 4.0, WH + 12, wall, roof, roof_h=11, rng=rng)
    # the keep: the north side of the courtyard, the great hall with its doors facing the duel ground
    KY = CY - 2.0
    B((34, 18, 20), (0, KY + 9, 10), wall, bevel=0.08)
    B((34.8, 18.8, 0.8), (0, KY + 9, 20.4), TRIM(), bevel=0.04)
    W.prism("keepRoof", 19, 35, 9, (0, KY + 9, 20.8), SLATE(), rot_z=R(90))
    for k in range(5): B((0.9, 0.9, 3.0), (-14 + k * 7, KY + 12, 27), P("#6a5a50"))                      # chimneys
    B((35, 0.5, 0.5), (0, KY + 9, 29.9), GOLD(), bevel=0.05)                                              # gold ridge crest
    for k in range(9): RW_finial(-16 + k * 4, KY + 9, 30.1)
    for k in range(6):                                                                                    # dormers on the courtyard slope
        dx = -12.5 + k * 5.0; B((1.8, 2.0, 2.0), (dx, KY + 3.2, 23.0), WHITE_STONE(), bevel=0.03)
        W.prism("dormer", 2.2, 2.4, 1.2, (dx, KY + 3.2, 24.0), SLATE(), rot_z=0)
        arch_window(dx, KY + 2.15, 22.8, 0.8, 1.0, WIN_GOLD())
    if detail == "full":
        for row, zz in enumerate((5.5, 12.5)):        # tall arched windows on the courtyard face, lit gold inside
            for k in range(8):
                x = -14 + k * 4.0
                if row == 0 and abs(x) < 4: continue
                arch_window(x, KY - 0.05, zz, 1.5, 3.4, WIN_GOLD() if rng.random() < 0.7 else WIN_DARK(), frame=TRIM())
                B((0.3, 0.5, 5.2), (x + 2.0, KY - 0.2, zz + 0.4), TRIM(), bevel=0.02)                    # pilasters
        B((34.2, 0.6, 0.5), (0, KY - 0.25, 9.4), TRIM(), bevel=0.02)                                    # string course
        # the great doors: a deep arch, gold-studded doors, the crest above, a balcony over them for the royals to watch from
        B((8, 2.0, 9.5), (0, KY - 0.9, 4.75), wall, bevel=0.06)
        B((4.4, 2.2, 5.6), (0, KY - 1.0, 2.8), P("#1e1410"), bevel=0); C(2.2, 2.2, (0, KY - 1.0, 5.6), P("#1e1410"), rot=(R(90), 0, 0), verts=20)
        for s in (-1, 1):
            B((2.0, 0.2, 5.0), (s * 1.05, KY - 2.05, 2.5), P("#6a3e22", rough=0.5), bevel=0.02)
            for r_ in range(4):
                for c_ in range(3): C(0.07, 0.06, (s * 1.05 - 0.6 + c_ * 0.6, KY - 2.2, 0.8 + r_ * 1.2), GOLD(), rot=(R(90), 0, 0), verts=8)
            C(0.12, 0.06, (s * 0.3, KY - 2.2, 2.6), GOLD(), rot=(R(90), 0, 0), verts=12)                  # ring handles
        for p_ in sun_crest(0, KY - 2.05, 8.3, 1.4): pass
        B((9, 2.4, 0.4), (0, KY - 2.6, 10.0), TRIM(), bevel=0.04)                                         # balcony
        for k in range(13): C(0.09, 0.9, (-4.2 + k * 0.7, KY - 3.6, 10.6), TRIM(), verts=8)
        B((9, 0.2, 0.16), (0, KY - 3.6, 11.1), TRIM(), bevel=0)
        for s in (-1, 1): banner(s * 7.5, KY - 0.2, 15.5, 2.2, 6.0)
        # grand stairs down to the yard
        for k in range(6): B((12 - k * 0.5, 0.7, 0.22 * (k + 1)), (0, KY - 3.4 - (5 - k) * 0.7, 0.11 * (k + 1)), T("white_sandstone_bricks", 1.2, "#eae2d0", 0.5), bevel=0.02)
        for s in (-1, 1):
            B((0.8, 4.4, 1.7), (s * 6.4, KY - 5.3, 0.85), wall, bevel=0.05)
            C(0.5, 0.2, (s * 6.4, KY - 7.2, 1.8), TRIM(), verts=16)
    # the bell tower, NW of the keep: tall, square, an open belfry with the bell, a slate spire (it falls later in the story)
    bell_tower(-30.0, 34.0, detail)
    # the academy roofs seen from far away: two more wings behind the keep
    for (x, y, w, d, h) in ((-26, 52, 18, 12, 14), (24, 50, 16, 14, 16), (0, 58, 26, 10, 12)):
        B((w, d, h), (x, y, h / 2), wall, bevel=0.06)
        if (x, y) == ROOF[:2]:   # the west wing has a flat roof terrace with a parapet: Ren and Lina's training spot (royals_roof.py)
            for s_ in (-1, 1):
                B((w + 0.6, 0.5, 1.1), (x, y + s_ * (d / 2 + 0.05), h + 0.55), wall, bevel=0.03); B((0.5, d + 0.6, 1.1), (x + s_ * (w / 2 + 0.05), y, h + 0.55), wall, bevel=0.03)
                B((w + 0.9, 0.7, 0.14), (x, y + s_ * (d / 2 + 0.05), h + 1.15), TRIM(), bevel=0.02); B((0.7, d + 0.9, 0.14), (x + s_ * (w / 2 + 0.05), y, h + 1.15), TRIM(), bevel=0.02)
            continue
        W.prism("wing", d + 0.8, w + 0.8, 6, (x, y, h), SLATE(), rot_z=R(90))
        for k in range(int(w // 3)):
            for fl in range(int(h // 4)): B((0.9, 0.2, 1.6), (x - w / 2 + 1.5 + k * 3, y - d / 2 - 0.05, 3 + fl * 4), WIN_GOLD() if rng.random() < 0.5 else WIN_DARK(), bevel=0)
    for (x, y) in ((-16, 64), (16, 64)): round_tower(x, y, 3.0, 24, wall, roof, roof_h=9)

BELL = (-30.0, 34.0)
ROOF = (-26.0, 52.0, 14.0)              # the west wing's flat roof terrace (x -35 .. -17, y 46 .. 58)
def bell_tower(x, y, detail="full", h=34.0):
    wall = WHITE_STONE()
    B((8, 8, h), (x, y, h / 2), wall, bevel=0.08)
    for k in range(4): B((8.6, 8.6, 0.5), (x, y, 8 + k * 7), TRIM(), bevel=0.03)                     # floor bands
    for k in range(3):
        arch_window(x, y - 4.05, 11 + k * 7, 1.1, 2.2, WIN_DARK(), frame=TRIM())
        arch_window(x + 4.05, y, 11 + k * 7, 1.1, 2.2, WIN_DARK(), face="x", frame=TRIM())
    # clock face on the south side
    C(1.8, 0.3, (x, y - 4.15, h - 4.0), TRIM(), rot=(R(90), 0, 0), verts=32); C(1.95, 0.25, (x, y - 4.1, h - 4.0), GOLD(), rot=(R(90), 0, 0), verts=32)
    B((0.14, 0.12, 1.1), (x, y - 4.35, h - 3.6), P("#2a2420"), bevel=0); B((0.12, 0.12, 1.5), (x + 0.5, y - 4.35, h - 4.0), P("#2a2420"), rot=(0, R(-65), 0), bevel=0)
    # belfry: four corner piers, open arches, the bell
    bz = h + 4.0
    for sx in (-1, 1):
        for sy in (-1, 1): B((1.4, 1.4, 8), (x + sx * 3.3, y + sy * 3.3, h + 4), wall, bevel=0.05)
    B((8.6, 8.6, 0.8), (x, y, h + 8.4), TRIM(), bevel=0.04)
    for s in (-1, 1): B((8, 0.8, 1.0), (x, y + s * 3.6, h + 0.5), wall, bevel=0.03)
    bell = cone(1.3, 2.0, (x, y, bz - 1.6), GOLD_D(), verts=24, rot_z=0, r2=0.55)  # the bell: wide mouth down
    bell.rotation_euler = (R(180), 0, 0)
    C(1.36, 0.2, (x, y, bz - 2.55), GOLD(), verts=24); C(0.6, 0.35, (x, y, bz - 0.45), GOLD_D(), verts=16)   # lip, crown
    C(0.25, 5.0, (x, y, bz - 0.1), P("#4a3a30"), rot=(0, R(90), 0), verts=8)                              # headstock beam
    cone(6.4, 14, (x, y, h + 8.8 + 7), SLATE(), verts=4, rot_z=45)
    C(0.1, 4, (x, y, h + 8.8 + 15), GOLD_D(), verts=8); sun_crest(x, y - 0.1, h + 8.8 + 17.2, 0.8)

# ------------------------------------------------------------------ the royal city on its plateau, and the palace
def royal_city(detail="far"):
    rng = random.Random(77); z = CITY_Z
    wallm = WHITE_STONE()
    # city wall along the plateau's south edge, with the great gate the road climbs to
    B((300, 3, 10), (110, 191, z + 5), wallm, bevel=0.1); merlons_x(-40, 260, 189.4, z + 10, wallm, d=1.2, step=3.0)
    for x in range(-30, 261, 30):
        if abs(x - GATE[0]) > 8: round_tower(x, 191, 3.2, 18, wallm, GOLD(), z0=z, roof_h=8, rng=rng)
    B((12, 5, 16), (GATE[0], 191, z + 8), wallm, bevel=0.1); B((6, 5.4, 9), (GATE[0], 191, z + 4.5), P("#1a1612"), bevel=0)
    C(3, 5.4, (GATE[0], 191, z + 9), P("#1a1612"), rot=(R(90), 0, 0), verts=20)
    for p_ in sun_crest(GATE[0], 188.4, z + 13, 2.0): pass
    for s in (-1, 1): banner(GATE[0] + s * 4.2, 188.3, z + 11, 2.2, 6.5)
    # streets of fine houses: white and cream walls, gold and blue roofs, almost every window lit gold
    walls = [T("white_sandstone_bricks", 2.2, c, 0.5) for c in ("#f4ecd8", "#efe0c0", "#f6f0e6")]
    roofs = [GOLD(), P("#3a5aa8", rough=0.4), SLATE()]
    for gx in range(-20, 241, 14):
        for gy in range(205, 330, 16):
            if abs(gx - PALACE[0]) < 40 and abs(gy - PALACE[1]) < 34: continue
            if abs(gx - GATE[0]) < 7 and gy < 260: continue                                    # the avenue up from the gate
            h = rng.choice((7, 9, 11, 13)); w = rng.uniform(8, 11)
            house(gx + rng.uniform(-1, 1), gy, w, 9, h, rng.choice(walls), rng.choice(roofs), lit=0.85, rng=rng, z=z)
            if rng.random() < 0.18: round_tower(gx + 4, gy + 3, 1.8, h + 8, rng.choice(walls), GOLD(), z0=z, roof_h=5, flag=False, rng=rng)
    # the avenue: lamps and banners from the gate to the palace stairs
    for k in range(10):
        yy = 200 + k * 9
        for s in (-1, 1): banner(GATE[0] + s * 6.5, yy, z + 5, 1.2, 3.4, rot_z=R(90 * s))
    palace()

def palace():
    x, y = PALACE; z = CITY_Z; wall = WHITE_STONE(); rng = random.Random(5)
    for k, (w, d, h) in enumerate(((70, 50, 14), (54, 38, 14), (36, 26, 14))):        # three stepped terraces
        zz = z + k * 14
        B((w, d, h), (x, y, zz + h / 2), wall, bevel=0.1); B((w + 1.2, d + 1.2, 1.0), (x, y, zz + h), TRIM(), bevel=0.05)
        merlons_x(x - w / 2, x + w / 2, y - d / 2 - 0.3, zz + h + 0.5, TRIM(), d=0.6, step=2.5)
        for c in range(int(w // 4)):
            for fl in range(3):
                arch_window(x - w / 2 + 2 + c * 4, y - d / 2 - 0.05, zz + 3 + fl * 4, 1.2, 2.0, WIN_GOLD() if rng.random() < 0.9 else WIN_DARK())
        for sx in (-1, 1):
            for sy in (-1, 1): round_tower(x + sx * w / 2, y + sy * d / 2, 3.5 - k * 0.4, h + 8, wall, GOLD(), z0=zz, roof_h=9 - k, rng=rng)
    for k in range(14): B((24 - k * 0.6, 1.2, 0.5 * (k + 1)), (x, y - 25 - 14 + k * 1.0, z + 0.25 * (k + 1)), TRIM(), bevel=0.02)   # grand stairs
    # the central spire and the glass crown that holds the crystal: the landmark seen from everywhere
    zt = z + 42
    C(9, 22, (x, y, zt + 11), wall, verts=32); C(9.8, 1.0, (x, y, zt + 22.5), GOLD(), verts=32)
    for k in range(12):
        a = k * math.pi / 6; C(0.45, 14, (x + math.cos(a) * 8.6, y + math.sin(a) * 8.6, zt + 30), GOLD(), verts=8)   # crown ribs
    C(9.2, 14, (x, y, zt + 30), _glass(), verts=32)
    cone(9.8, 8, (x, y, zt + 41), GOLD(), verts=32, rot_z=0); C(0.25, 8, (x, y, zt + 49), GOLD(), verts=8)
    crystal(CRYSTAL, 7.0, glow=14.0, cracked=CRACKED)
    W.light("crystalL", "POINT", CRYSTAL, hexc("#ffe8a8"), 60000, 3.0)

def _glass():
    m = bpy.data.materials.new("crownGlass"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.8, 0.9, 1.0, 1); b.inputs["Roughness"].default_value = 0.05
    b.inputs["Transmission Weight"].default_value = 0.9; b.inputs["Alpha"].default_value = 0.35
    try: m.surface_render_method = "BLENDED"
    except Exception: pass
    return m

def crystal(loc, h, glow=8.0, cracked=False, col="#ffe9a8"):
    """THE CRYSTAL: a tall six-sided bipyramid of pale gold light, with smaller shards round its foot"""
    x, y, z = loc; m = P(col, emit=col, strength=glow, rough=0.1)
    cone(h * 0.22, h * 0.62, (x, y, z + h * 0.19), m, verts=6, rot_z=0)
    o = cone(h * 0.22, h * 0.38, (x, y, z - h * 0.31), m, verts=6, rot_z=0); o.rotation_euler = (R(180), 0, 0)
    rng = random.Random(int(x))
    for k in range(7):
        a = k / 7 * 2 * math.pi; s = rng.uniform(0.18, 0.32) * h
        sh = cone(s * 0.2, s, (x + math.cos(a) * h * 0.2, y + math.sin(a) * h * 0.2, z - h * 0.3), m, verts=6, rot_z=0)
        sh.rotation_euler = (math.sin(a) * R(-25), math.cos(a) * R(25), 0)
    if cracked:   # Ren's crack: a dark zigzag down the front face
        pts = [(0, -0.02, 0.45), (0.06, 0, 0.25), (-0.04, 0, 0.05), (0.05, 0, -0.15), (-0.02, 0, -0.3)]
        for (a_, b_) in zip(pts, pts[1:]):
            mx, mz = (a_[0] + b_[0]) / 2 * h, (a_[2] + b_[2]) / 2 * h; L = math.hypot((b_[0] - a_[0]) * h, (b_[2] - a_[2]) * h)
            B((0.05 * h / 4, 0.05, L), (x + mx, y - h * 0.2, z + mz), P("#3a2a10"), rot=(0, math.atan2(b_[0] - a_[0], b_[2] - a_[2]), 0), bevel=0)

# ------------------------------------------------------------------ the gray streets (Ordinaries), downhill south
def gray_streets(detail="far"):
    rng = random.Random(33)
    walls = [GRAY_WALL(), GRAY_WOOD(), T("worn_plaster_wall", 2.5, "#8e8a82", 0.6)]
    roofs = [P("#5a5550", noise=0.3), P("#6a5e50", noise=0.3), T("roof_slates_02", 2.0, "#55565c", 0.6)]
    for gx in range(-60, 61, 11):
        for gy in range(-100, -171, -12):
            if abs(gx) < 4: continue                                                           # the main lane
            h = rng.choice((4.5, 5.5, 6.5)); w = rng.uniform(6.5, 9)
            face = 180 if ((-100 - gy) // 12) % 2 else 0                                        # rows face each other in pairs across a lane
            house(gx + rng.uniform(-0.8, 0.8), gy, w, 7, h, rng.choice(walls), rng.choice(roofs), rot_z=R(face + rng.uniform(-3, 3)),
                  lit=0.25, rng=rng, poor=True, door=rng.choice(("#5a4e42", "#4a4640", "#6a5a48")))
    for k in range(18): tree(rng.uniform(-70, 70), rng.uniform(-180, -95), rng.uniform(4, 6), rot=rng.uniform(0, 6)) if detail == "full" else None

def city_road(detail="far"):
    """the road from the gray streets up to the royal gate: packed earth, then paving where the royal land begins"""
    pts = [(4, -96), (30, -70), (55, -30), (62, 30), (60, 100), (60, 150), (GATE[0], 186)]
    dirt = P("#8a7a62", noise=0.3); pave = T("worn_brick_path", 1.6, "#d8ccb0", 0.5)
    for (a, b) in zip(pts, pts[1:]):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; L = math.hypot(b[0] - a[0], b[1] - a[1]); ang = math.atan2(b[1] - a[1], b[0] - a[0])
        B((L + 6, 8, 0.12), (mx, my, 0.03), pave if my > 60 else dirt, rot=(0, 0, ang), bevel=0)
    # the ramp up the plateau cliff
    B((10, 44, 0.6), (GATE[0], 168, CITY_Z / 2), pave, rot=(math.atan2(CITY_Z, 44), 0, 0), bevel=0)
    for k in range(12):   # lamps along the paved stretch
        t = k / 11; x = 61 + 0 * t; y = 70 + t * 110
        for s in (-1, 1): lamp(x + s * 5.5, y, z=max(0.0, (y - 146) / 44 * CITY_Z) if y > 146 else 0.0, h=4.2, warm=(detail == "full"))

# ------------------------------------------------------------------ interiors: rooms whose windows look out onto the world
def wall(axis, a0, a1, fixed, z0, h, t, m, holes=()):
    """a wall from a0 to a1 along `axis` ('x' or 'y') at the other coordinate `fixed`, with openings
    holes = [(centre, bottom, width, height)] measured along the wall and up from z0"""
    def seg(c0, c1, zb, zt):
        if c1 - c0 < 0.01 or zt - zb < 0.01: return
        c, L = (c0 + c1) / 2, c1 - c0
        B((L, t, zt - zb) if axis == "x" else (t, L, zt - zb), ((c, fixed) if axis == "x" else (fixed, c)) + (z0 + (zb + zt) / 2,), m, bevel=0)
    cur = a0
    for (c, b, w_, hh) in sorted(holes):
        seg(cur, c - w_ / 2, 0, h); seg(c - w_ / 2, c + w_ / 2, 0, b); seg(c - w_ / 2, c + w_ / 2, b + hh, h); cur = c + w_ / 2
    seg(cur, a1, 0, h)

def window_frame(axis, c, fixed, zb, w_, h_, inward, frame=None, sill=None, mull=True):
    """frame, cross mullions and a sill round an opening; inward = +1/-1 towards the room on the fixed axis"""
    frame = frame or TRIM(); sill = sill or TRIM()
    def b(sz, along, z, off=0.0):
        loc = (along, fixed + inward * off, z) if axis == "x" else (fixed + inward * off, along, z)
        size = sz if axis == "x" else (sz[1], sz[0], sz[2])
        B(size, loc, frame, bevel=0.01)
    for s in (-1, 1): b((0.16, 0.36, h_ + 0.16), c + s * (w_ / 2 + 0.04), zb + h_ / 2)
    b((w_ + 0.3, 0.36, 0.16), c, zb + h_ + 0.04)
    sz = (w_ + 0.5, 0.5, 0.12); loc = (c, fixed + inward * 0.18, zb - 0.02) if axis == "x" else (fixed + inward * 0.18, c, zb - 0.02)
    B(sz if axis == "x" else (sz[1], sz[0], sz[2]), loc, sill, bevel=0.01)
    if mull:
        b((0.06, 0.1, h_), c, zb + h_ / 2); b((w_, 0.1, 0.06), c, zb + h_ * 0.62)

def floor_checker(x0, x1, y0, y1, z, a="#efe8da", b_="#3a3632", tile=1.0):
    for i in range(int((x1 - x0) / tile)):
        for j in range(int((y1 - y0) / tile)):
            B((tile, tile, 0.06), (x0 + (i + 0.5) * tile, y0 + (j + 0.5) * tile, z), P(a if (i + j) % 2 else b_, rough=0.25), bevel=0.01)

def chandelier(x, y, z, r=1.2, n=8, energy=300):
    C(0.03, 1.6, (x, y, z + 0.8), P("#2a2420"), verts=6)
    C(r, 0.08, (x, y, z), GOLD(), verts=24); C(r * 0.4, 0.3, (x, y, z - 0.1), GOLD(), verts=16)
    flame = P("#ffd070", emit="#ffc050", strength=25)
    for k in range(n):
        a = k / n * 2 * math.pi; px, py = x + math.cos(a) * r, y + math.sin(a) * r
        C(0.05, 0.22, (px, py, z + 0.15), P("#f4efe4"), verts=8); cone(0.035, 0.1, (px, py, z + 0.31), flame, verts=6, rot_z=0)
    W.light("chand", "POINT", (x, y, z + 0.2), hexc("#ffc880"), energy, 0.6)

def frame_pic(axis, c, fixed, z, w_, h_, inward, pic="#7a5a3a", seed=0):
    """a gilt frame with a simple painted portrait (head, shoulders, background) on a wall"""
    rng = random.Random(seed)
    def b(sz, along, zz, off, m):
        loc = (along, fixed + inward * off, zz) if axis == "x" else (fixed + inward * off, along, zz)
        B(sz if axis == "x" else (sz[1], sz[0], sz[2]), loc, m, bevel=0.01)
    b((w_ + 0.2, 0.08, h_ + 0.2), c, z, 0.04, GOLD()); b((w_, 0.06, h_), c, z, 0.08, P(pic))
    b((w_ * 0.5, 0.04, h_ * 0.3), c, z - h_ * 0.33, 0.11, P(rng.choice(("#5a2a6a", "#2a3a6a", "#6a2a2a"))))
    b((w_ * 0.26, 0.04, w_ * 0.26), c, z + h_ * 0.02, 0.11, P(rng.choice(SKINS)))
    b((w_ * 0.3, 0.04, w_ * 0.07), c, z + h_ * 0.17, 0.12, GOLD())

SKINS = ["#f0cfae", "#d9a27a", "#b98562", "#f3d6bd", "#8d5a3c", "#e8b896"]
HAIRC = ["#1c1a1a", "#3a2a1e", "#8a5a2a", "#d8b060", "#5a3a22", "#b0502a", "#e0c070", "#2a2624"]
def extras(cast, people, seed=1):
    """background people from the cast's template extras (gold_student_a/b, gray_student_a/b, royal_guard...),
    each with its own skin and hair colour so nobody is a clone. people: (template, x, y, yaw, pose, face[, z])"""
    import copy, r6
    rng = random.Random(seed); made = []
    for i, p in enumerate(people):
        tpl, x, y, yaw, pose, face = p[:6]; z = p[6] if len(p) > 6 else 0.0; seat = p[7] if len(p) > 7 else None
        if tpl not in cast: continue
        sp = copy.deepcopy(cast[tpl]); sp["skin"] = rng.choice(SKINS)
        for h in sp.get("hair", {}).get("roblox", []): h["color"] = rng.choice(HAIRC)
        made.append(r6.avatar(f"x{seed}_{i}", sp, (x, y, z), yaw=yaw, pose=pose, face=face, seat_h=seat))
    return made

def academy_lane():
    """the lane out of the academy gate down to the gray streets: packed snow, wheel ruts, fence posts, trees"""
    pts = [(0, -24), (-2, -50), (3, -75), (4, -96)]; dirt = P("#b8ac98", noise=0.3)
    rng = random.Random(41)
    for (a, b) in zip(pts, pts[1:]):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2; L = math.hypot(b[0] - a[0], b[1] - a[1]); ang = math.atan2(b[1] - a[1], b[0] - a[0])
        B((L + 5, 6, 0.08), (mx, my, 0.02), dirt, rot=(0, 0, ang), bevel=0)
        for t in (0.2, 0.5, 0.8):
            for s in (-1, 1):
                fx, fy = a[0] + (b[0] - a[0]) * t + s * 4.2, a[1] + (b[1] - a[1]) * t
                B((0.18, 0.18, 1.2), (fx, fy, 0.6), P("#6a5040"), bevel=0.01)
                tree(fx + s * rng.uniform(3, 9), fy + rng.uniform(-3, 3), rng.uniform(4.5, 7), rot=rng.uniform(0, 6))

def build(look="day", academy_d="full", gray="far", city="far", road="far", snow=False):
    """build the shared world; set scripts call this first, then dress their own patch of it"""
    sun = sky(look); ground(snow)
    if academy_d: academy(academy_d, snow); academy_lane()
    if city: royal_city(city)
    if gray: gray_streets(gray)
    if road: city_road(road)
    return sun

