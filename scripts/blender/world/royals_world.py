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

SHUT_POOR = ("#5a6670", "#6a5a48", "#4e5a4e", "#706458"); SHUT_RICH = ("#2a4a8c", "#1f5a3a", "#7a1f24", "#f4efe4")
FLOWERS = ("#e8486a", "#f2d040", "#b05ae0", "#ffffff", "#ff8a3a", "#4a8ae8")
def house(x, y, w, d, h, wall, roof, rot_z=0.0, lit=0.5, rng=None, poor=False, chimney=True, door="#5a3a28", z=0.0, fine=True):
    """a blocky town house, front faces -y before rot_z. Stone footing, corner posts (poor: timber frame with braces;
    rich: stone quoins and cornices), framed windows with sills, lintels, shutters and window boxes, side windows,
    a planked door with frame, step, handle and lamp, tiled roof courses, eave boards, ridge cap, brick chimney with
    pots, a downpipe, and street clutter at the door. fine=False keeps only the shapes that read from far away."""
    rng = rng or random.Random(int(x * 13 + y * 7))
    root = bpy.data.objects.new("house", None); bpy.context.scene.collection.objects.link(root)
    parts = []; A = parts.append
    TIMBER = P("#4a3626", rough=0.8, noise=0.2); STONE = P("#7a746c" if poor else "#d8ceb8", noise=0.35, rough=0.9)
    FRAME = P("#5a4a3a") if poor else TRIM(); hr = h * 0.45 + 1.0; dd = d + 0.9
    A(B((w, d, h), (0, 0, h / 2), wall, bevel=0.04))
    A(W.prism("roof", dd, w + 0.8, hr, (0, 0, h), roof, rot_z=R(90)))                # prism ridge runs along its local y: turned to run along x
    floors = max(1, int(h // 3)); cols = max(1, int(w // 2.2))
    if fine:
        A(B((w + 0.24, d + 0.24, 0.55), (0, 0, 0.27), STONE, bevel=0.04))              # footing
        for sx in (-1, 1):
            for sy in (-1, 1):
                if poor: A(B((0.3, 0.3, h), (sx * w / 2, sy * d / 2, h / 2), TIMBER, bevel=0.02))   # corner posts
                else:
                    for k in range(int(h / 0.7)): A(B((0.5 if k % 2 else 0.32, 0.5 if k % 2 == 0 else 0.32, 0.6), (sx * (w / 2 + 0.02), sy * (d / 2 + 0.02), 0.35 + k * 0.7), STONE, bevel=0.03))   # quoins
        for fl in range(1, floors + 1):                                                # floor beams / cornices
            zz = min(fl * 3.0, h - 0.15)
            A(B((w + 0.1, 0.26, 0.24), (0, -d / 2 - 0.05, zz), TIMBER if poor else TRIM(), bevel=0.02))
            for sx in (-1, 1): A(B((0.26, d + 0.1, 0.24), (sx * (w / 2 + 0.05), 0, zz), TIMBER if poor else TRIM(), bevel=0.02))
        a = math.atan2(hr, dd / 2); sa, ca = math.sin(a), math.cos(a)
        for t in (0.18, 0.38, 0.58, 0.78):                                             # roof courses: tile rows on both slopes
            for s in (-1, 1):
                A(B((w + 0.8, 0.06, 0.06), (0, s * dd / 2 * (1 - t) + s * sa * 0.04, h + hr * t + ca * 0.04), P("#2a2622", rough=0.8), rot=(R(-s * math.degrees(a)), 0, 0), bevel=0))
        A(B((w + 1.0, 0.22, 0.22), (0, 0, h + hr + 0.04), TIMBER if poor else GOLD_D(), bevel=0.02))   # ridge cap
        for s in (-1, 1): A(B((w + 0.9, 0.08, 0.3), (0, s * dd / 2, h + 0.02), TIMBER, bevel=0.01))     # eave boards
        for sx in (-1, 1):                                                             # verge boards up the gables
            for s in (-1, 1):
                L = math.hypot(hr, dd / 2); A(B((0.1, L, 0.22), (sx * (w / 2 + 0.42), s * dd / 4, h + hr / 2), TIMBER, rot=(R(s * math.degrees(a)), 0, 0), bevel=0.01))
        A(C(0.07, h, (w / 2 - 0.25, -d / 2 - 0.12, h / 2), P("#3a3a3c", rough=0.4), verts=8))           # downpipe
        A(C(0.12, w + 0.6, (0, -dd / 2 + 0.05, h - 0.05), P("#3a3a3c", rough=0.4), rot=(0, R(90), 0), verts=8))   # gutter
    for fl in range(floors):
        for c in range(cols):
            wx = -w / 2 + (c + 0.5) * w / cols; wz = 1.7 + fl * 3.0
            if fl == 0 and c == cols // 2:                                              # the door
                A(B((1.0, 0.2, 2.0), (wx, -d / 2, 1.0 + (0.12 if fine else 0)), P(door, rough=0.5), bevel=0.02))
                if fine:
                    for k in (-1, 0, 1): A(B((0.03, 0.04, 1.9), (wx + k * 0.3, -d / 2 - 0.1, 1.12), P("#2a2018"), bevel=0))   # plank seams
                    for s in (-1, 1): A(B((0.16, 0.26, 2.3), (wx + s * 0.6, -d / 2 - 0.04, 1.15), FRAME, bevel=0.02))
                    A(B((1.5, 0.3, 0.2), (wx, -d / 2 - 0.05, 2.35), FRAME, bevel=0.02))                        # lintel
                    A(B((1.4, 0.6, 0.16), (wx, -d / 2 - 0.35, 0.08), STONE, bevel=0.03))                        # step
                    A(C(0.04, 0.06, (wx + 0.35, -d / 2 - 0.13, 1.1), P("#c8a040" if not poor else "#4a4440", rough=0.3), rot=(R(90), 0, 0), verts=8))   # handle
                    A(B((0.22, 0.22, 0.32), (wx + 0.85, -d / 2 - 0.2, 2.2), WIN_GOLD() if rng.random() < lit + 0.2 else P("#2a2420"), bevel=0.02))   # door lamp
                    A(B((0.06, 0.24, 0.06), (wx + 0.85, -d / 2 - 0.08, 2.42), P("#2a2420"), bevel=0))
                    if not poor or rng.random() < 0.5: A(B((0.5, 0.04, 0.28), (wx, -d / 2 - 0.16, 2.0 + 0.4), P("#2a3a5a" if not poor else "#5a5048"), bevel=0.01))   # house plaque
                continue
            if poor and rng.random() < 0.3:                                              # boarded window
                A(B((1.0, 0.12, 1.2), (wx, -d / 2 - 0.02, wz), P("#6e5e48", noise=0.3), bevel=0))
                for k in (-1, 1): A(B((1.2, 0.06, 0.14), (wx, -d / 2 - 0.1, wz + k * 0.25), P("#8a7458"), rot=(0, R(k * 12), 0), bevel=0))
                if fine:
                    for k in (-1, 1): A(B((0.05, 0.05, 0.05), (wx + k * 0.5, -d / 2 - 0.14, wz + 0.25), P("#2a2a2a"), bevel=0))   # nails
                continue
            A(B((0.9, 0.12, 1.2), (wx, -d / 2 - 0.01, wz), WIN_GOLD() if rng.random() < lit else WIN_DARK(), bevel=0))
            A(B((1.1, 0.2, 0.12), (wx, -d / 2 - 0.08, wz - 0.66), TRIM() if not poor else P("#8a8478")))
            if not fine: continue
            for s in (-1, 1): A(B((0.1, 0.16, 1.3), (wx + s * 0.5, -d / 2 - 0.06, wz), FRAME, bevel=0.01))   # frame sides
            A(B((1.2, 0.24, 0.18), (wx, -d / 2 - 0.08, wz + 0.68), FRAME if poor else TRIM(), bevel=0.02))     # lintel
            A(B((0.06, 0.14, 1.2), (wx, -d / 2 - 0.07, wz), FRAME, bevel=0)); A(B((0.9, 0.14, 0.06), (wx, -d / 2 - 0.07, wz + 0.1), FRAME, bevel=0))   # cross mullions
            sc = rng.choice(SHUT_POOR if poor else SHUT_RICH)
            if rng.random() < 0.75:                                                      # shutters, one hanging crooked on a poor house
                for s in (-1, 1):
                    crook = R(rng.uniform(-14, 14)) if poor and rng.random() < 0.25 else 0
                    A(B((0.45, 0.06, 1.25), (wx + s * 0.78, -d / 2 - 0.08, wz), P(sc, rough=0.7), rot=(0, crook, 0), bevel=0.01))
                    for k in (-1, 1): A(B((0.36, 0.08, 0.05), (wx + s * 0.78, -d / 2 - 0.11, wz + k * 0.35), P("#2a2420" if poor else sc), bevel=0))   # battens
            if rng.random() < (0.25 if poor else 0.6):                                    # window box with flowers / herbs
                A(B((1.0, 0.26, 0.22), (wx, -d / 2 - 0.24, wz - 0.82), P("#5a3a28" if poor else "#f4efe4"), bevel=0.02))
                for k in range(5):
                    A(B((0.14, 0.14, 0.14), (wx - 0.4 + k * 0.2, -d / 2 - 0.24, wz - 0.64), P("#4a7a3a" if poor else rng.choice(FLOWERS)), bevel=0.04))
    if fine:                                                                             # side windows
        for sx in (-1, 1):
            for fl in range(floors):
                if rng.random() < 0.7:
                    A(B((0.12, 0.8, 1.0), (sx * (w / 2 + 0.01), rng.uniform(-d / 4, d / 4), 1.7 + fl * 3.0), WIN_GOLD() if rng.random() < lit else WIN_DARK(), bevel=0))
        if poor:                                                                         # timber braces, damp stains, a patched roof, clutter
            for fl in range(floors):
                for s in (-1, 1):
                    L = math.hypot(1.0, 2.6); A(B((0.18, 0.14, L), (s * (w / 2 - 0.55), -d / 2 - 0.04, 1.5 + fl * 3.0), TIMBER, rot=(0, R(s * 21), 0), bevel=0.01))
            for k in range(rng.randint(1, 3)):
                A(B((rng.uniform(0.6, 1.6), 0.03, rng.uniform(0.4, 1.2)), (rng.uniform(-w / 2 + 0.6, w / 2 - 0.6), -d / 2 - 0.02, rng.uniform(0.7, h - 0.8)), P("#5a5850", rough=1.0, noise=0.4), bevel=0))
            if rng.random() < 0.6: A(B((1.2, 0.9, 0.1), (rng.uniform(-w / 4, w / 4), -dd / 4, h + hr / 2 + 0.06), P("#6b5a44", noise=0.3), rot=(R(math.degrees(a)), 0, 0)))
            for k in range(rng.randint(2, 4)):
                kind = rng.random(); cx = rng.choice((-1, 1)) * rng.uniform(1.0, w / 2 - 0.4); cy = -d / 2 - rng.uniform(0.4, 0.8)
                if kind < 0.3: A(C(0.3, 0.75, (cx, cy, 0.38), P("#6a4a30", noise=0.3), verts=12)); A(C(0.31, 0.05, (cx, cy, 0.6), P("#3a3a3c"), verts=12))   # barrel
                elif kind < 0.55: A(B((0.6, 0.5, 0.5), (cx, cy, 0.25), P("#7a6248", noise=0.3), rot=(0, 0, R(rng.uniform(-20, 20))), bevel=0.02))   # crate
                elif kind < 0.75:                                                        # firewood stack
                    for j in range(6): A(C(0.08, 0.9, (cx, cy + (j % 3) * 0.17, 0.08 + (j // 3) * 0.16), P("#7a5a3a"), rot=(0, R(90), 0), verts=6))
                elif kind < 0.9: A(C(0.15, 0.3, (cx, cy, 0.15), P("#6a6a68", rough=0.4), verts=10))   # bucket
                else: A(B((0.05, 0.05, 1.3), (cx, cy + 0.3, 0.62), P("#8a6a4a"), rot=(R(-12), 0, 0), bevel=0)); A(B((0.3, 0.08, 0.3), (cx, cy + 0.17, 0.1), P("#b8a060"), bevel=0))   # broom
        elif rng.random() < 0.7:                                                         # rich: planters by the door
            for s in (-1, 1):
                px = s * 1.3 + (-w / 2 + (cols // 2 + 0.5) * w / cols)
                A(B((0.5, 0.5, 0.5), (px, -d / 2 - 0.5, 0.25), P("#f4efe4"), bevel=0.04)); A(B((0.42, 0.42, 0.5), (px, -d / 2 - 0.5, 0.65), P("#3e6a32", noise=0.2), bevel=0.12))
    if chimney:
        cx_, cy_ = w * 0.3, d * 0.15
        A(B((0.7, 0.7, 2.0 + hr * 0.4), (cx_, cy_, h + 0.4 + (2.0 + hr * 0.4) / 2), T("red_brick", 0.6, "#8a5a48", 0.6) if fine else P("#6a5a50", noise=0.3)))
        if fine:
            ct = h + 0.4 + 2.0 + hr * 0.4
            A(B((0.9, 0.9, 0.14), (cx_, cy_, ct + 0.07), STONE, bevel=0.02))
            for s in (-1, 1): A(C(0.11, 0.35, (cx_ + s * 0.18, cy_, ct + 0.3), P("#a0603a", rough=0.6), verts=10))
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

def cake_splat(root, rng, CREAM, PINK, WHITE, BLUE, SPONGE, JAM, SPR):
    """The cake dropped and crushed (zaiyh: "splatted and crushed, not just sitting on the floor"): the plate cracked
    into pieces, the tiers squashed into a low lump of sponge and frosting, frosting thrown out in streaks and drops,
    chunks broken off with their layers showing, the top tier rolled off on its side, MOM half smeared, snapped candles."""
    ps = []; PLATE, RIM, MUDW, RED = P("#f4f2ee", rough=0.25), P("#6a8ac8", rough=0.3), P("#6a5444", rough=0.6), P("#d8203a", rough=0.25)
    pol = lambda r, a, zz: (math.cos(a) * r, math.sin(a) * r, zz)
    tilt = lambda d: (R(rng.uniform(-d, d)), R(rng.uniform(-d, d)))
    for k in range(7):                                                                          # the plate, cracked, its pieces pushed apart
        a = k * 2 * math.pi / 7 + rng.uniform(-0.15, 0.15); push = rng.uniform(1.05, 1.35)
        ps.append(B((0.13, 0.09, 0.01), pol(0.15 * push, a, 0.006), PLATE, rot=tilt(10) + (a,), bevel=0.003))
        ps.append(B((0.012, 0.11, 0.014), pol(0.27 * push, a, 0.01), RIM, rot=tilt(10) + (a,), bevel=0.003))
    for k in range(30):                                                                         # the squashed body: a low lump, highest in the middle
        r = 0.21 * math.sqrt(rng.random()); a = rng.uniform(0, 2 * math.pi); h = 0.025 + 0.075 * (1 - r / 0.22) * rng.uniform(0.6, 1.0)
        sz = rng.uniform(0.07, 0.14); m = rng.choice((SPONGE, SPONGE, CREAM, PINK, CREAM, WHITE))
        ps.append(B((sz, sz * rng.uniform(0.6, 1.1), h), pol(r, a, h / 2 + 0.01), m, rot=tilt(14) + (rng.uniform(0, 3),), bevel=min(0.02, h * 0.4)))
    for k in range(8):                                                                          # jam smeared over the top
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0, 0.16)
        ps.append(B((rng.uniform(0.04, 0.1), rng.uniform(0.015, 0.03), 0.008), pol(r, a, 0.1 * (1 - r / 0.22) + 0.012), JAM, rot=(0, 0, rng.uniform(0, 3)), bevel=0.003))
    for k in range(24):                                                                         # frosting thrown out in streaks, thinning, a drop at the end
        a = rng.uniform(0, 2 * math.pi); r0 = rng.uniform(0.17, 0.22); L = rng.uniform(0.05, 0.2); w = rng.uniform(0.04, 0.09)
        m = rng.choice((WHITE, PINK, CREAM, WHITE, PINK))
        for j in range(3):
            ps.append(B((L / 3 * 1.08, w * (1 - 0.28 * j), 0.012 - 0.003 * j), pol(r0 + L * (j + 0.5) / 3, a, 0.006), m, rot=(0, 0, a), bevel=0.004))
        d = rng.uniform(0.012, 0.028); ps.append(B((d, d, 0.01), pol(r0 + L + rng.uniform(0.03, 0.12), a + rng.uniform(-0.1, 0.1), 0.005), m, bevel=d * 0.4))
    for k in range(4):                                                                          # chunks broken off, layers showing, tipped over
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0.3, 0.55); cx, cy, _ = pol(r, a, 0); rz = rng.uniform(0, 3); tx, ty = tilt(25); zz = 0.0
        for m, h in ((SPONGE, 0.04), (JAM, 0.01), (SPONGE, 0.04), (rng.choice((CREAM, PINK)), 0.018)):
            ps.append(B((0.09, 0.07, h), (cx, cy, zz + h / 2 + 0.01), m, rot=(tx, ty, rz), bevel=0.005)); zz += h
    from mathutils import Euler, Vector                                                         # the top tier rolled off on its side, glaze and drips facing out
    e = Euler((R(84), R(6), R(rng.uniform(0, 360)))); tp = Vector((0.33, -0.1, 0.11)); e_s = 0.8; ax = e.to_matrix() @ Vector((0, 0, 1))
    ps.append(C(0.13 * e_s, 0.1 * e_s, tuple(tp), PINK, rot=tuple(e), verts=28)); ps.append(C(0.134 * e_s, 0.014, tuple(tp + ax * 0.055 * e_s), WHITE, rot=tuple(e), verts=28))
    ps.append(B((0.1, 0.05, 0.03), (tp.x, tp.y, 0.012), PINK, rot=(0, 0, e.z), bevel=0.01))   # its crushed side flattened on the ground
    slab = (-0.3, 0.2); ps.append(B((0.22, 0.09, 0.02), (slab[0], slab[1], 0.012), CREAM, rot=(0, 0, R(-14)), bevel=0.008))   # MOM, on a slab of side frosting
    t = W.text("MO", (slab[0] - 0.02, slab[1], 0.026), 0.06, P("#c8304a", rough=0.3), extrude=0.003); t.rotation_euler = (0, 0, R(-14)); ps.append(t)
    ps.append(B((0.06, 0.02, 0.004), (slab[0] + 0.08, slab[1] - 0.015, 0.024), P("#c8304a", rough=0.3), rot=(0, 0, R(-40)), bevel=0.002))   # the last M, smeared
    for k in range(5):                                                                          # strawberries: squashed flat, one rolled away whole
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0.1, 0.4)
        if k: ps.append(C(rng.uniform(0.018, 0.026), 0.01, pol(r, a, 0.012 if r > 0.22 else 0.09), RED, verts=10))
        else: ps.append(cone(0.022, 0.04, pol(0.62, a, 0.02), RED, verts=10, rot_z=40))
    for k in range(70):                                                                         # sprinkles everywhere
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0, 0.6)
        ps.append(B((0.014, 0.004, 0.004), pol(r, a, 0.1 * max(0, 1 - r / 0.22) + 0.01), rng.choice(SPR), rot=(0, 0, rng.uniform(0, 3.1)), bevel=0))
    for k in range(3):                                                                          # candles snapped in two, rolled away
        a = rng.uniform(0, 2 * math.pi)
        for j in range(2):
            r = rng.uniform(0.3, 0.7); cx, cy, _ = pol(r, a + j * 0.4, 0); rz = rng.uniform(0, 3)
            for q in range(2): ps.append(C(0.008, 0.018, (cx + math.cos(rz) * q * 0.018, cy + math.sin(rz) * q * 0.018, 0.008), WHITE if (q + j) % 2 else BLUE, rot=(R(90), 0, rz + R(90)), verts=10))
    for k in range(14):                                                                         # mud flecks kicked onto it
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0.05, 0.55)
        ps.append(B((rng.uniform(0.015, 0.04),) * 2 + (0.006,), pol(r, a, 0.1 * max(0, 1 - r / 0.22) + 0.012), MUDW, rot=(0, 0, rng.uniform(0, 3)), bevel=0.002))
    for p_ in ps: p_.parent = root
    return root

def cake(x, y, z, rot_z=0.0, lit=True, ruined=False, seed=5):
    """Mom's birthday cake (front -y before rot_z; base at z): blue-rimmed plate, cream bottom tier with Lina-blue ribbon and
    bow, pink top tier with white drips, piped bead and shell borders, rosettes, strawberries, sprinkles, three striped
    candles and MOM in red icing. ruined=True: the same cake face down in the mud, a broken slice, splats, loose candles."""
    rng = random.Random(seed); root = bpy.data.objects.new("cake", None); bpy.context.scene.collection.objects.link(root)
    CREAM, PINK, WHITE = P("#f7efe2", rough=0.45), P("#f2bfd0", rough=0.4), P("#fffaf2", rough=0.35)
    BLUE, SPONGE, JAM = P("#3a6ae8", rough=0.5), P("#e8c48a", rough=0.9, noise=0.3), P("#b8283a", rough=0.3)
    SPR = [P(c, rough=0.4) for c in ("#e8486a", "#4a8ae8", "#f2d040", "#5ac87a", "#b05ae0")]
    if ruined: root.location = (x, y, z); root.rotation_euler = (0, 0, R(rot_z)); return cake_splat(root, rng, CREAM, PINK, WHITE, BLUE, SPONGE, JAM, SPR)
    ps = []; a_ = lambda k, n: k * 2 * math.pi / n
    ps += [C(0.27, 0.025, (0, 0, 0.0125), P("#f4f2ee", rough=0.25), verts=40), C(0.28, 0.012, (0, 0, 0.022), P("#6a8ac8", rough=0.3), verts=40),
           C(0.25, 0.004, (0, 0, 0.027), P("#f8f6f2", rough=0.2), verts=40)]                                      # plate, blue rim
    ps += [C(0.2, 0.14, (0, 0, 0.095), CREAM, verts=40), C(0.205, 0.012, (0, 0, 0.168), CREAM, verts=40)]          # bottom tier + frosted top
    ps += [C(0.203, 0.03, (0, 0, 0.085), BLUE, verts=40)]                                                         # ribbon
    for s in (-1, 1): ps.append(B((0.06, 0.012, 0.04), (s * 0.03, -0.212, 0.09), BLUE, rot=(0, R(s * 25), 0), bevel=0.006))   # the bow
    for s in (-1, 1): ps.append(B((0.014, 0.008, 0.05), (s * 0.014, -0.21, 0.06), BLUE, rot=(0, R(s * 15), 0), bevel=0.003))
    ps.append(B((0.018, 0.014, 0.018), (0, -0.216, 0.088), BLUE, bevel=0.005))
    for k in range(32):                                                                                          # bead border at the base
        a = a_(k, 32); ps.append(B((0.024, 0.024, 0.022), (math.cos(a) * 0.205, math.sin(a) * 0.205, 0.04), WHITE, rot=(0, 0, a), bevel=0.009))
    for k in range(28):                                                                                          # pink shell border on the ledge
        a = a_(k, 28); ps.append(B((0.03, 0.02, 0.018), (math.cos(a) * 0.188, math.sin(a) * 0.188, 0.178), PINK, rot=(R(10), 0, a + R(90)), bevel=0.008))
    for k in range(10):                                                                                          # pink dot swags on the side
        a = a_(k, 10) + 0.31
        for j in range(3):
            t = (j - 1) * 0.1; ps.append(B((0.013, 0.013, 0.013), (math.cos(a + t) * 0.203, math.sin(a + t) * 0.203, 0.135 - (1 - abs(j - 1)) * 0.018), PINK, bevel=0.005))
    ps += [C(0.135, 0.11, (0, 0, 0.229), PINK, verts=36), C(0.139, 0.014, (0, 0, 0.29), WHITE, verts=36)]          # top tier + white glaze
    for k in range(18):                                                                                          # glaze drips
        a = a_(k, 18) + rng.uniform(-0.08, 0.08); L = rng.uniform(0.02, 0.065)
        ps.append(B((0.022, 0.012, L), (math.cos(a) * 0.137, math.sin(a) * 0.137, 0.29 - L / 2), WHITE, rot=(0, 0, a + R(90)), bevel=0.005))
        ps.append(B((0.024, 0.016, 0.016), (math.cos(a) * 0.138, math.sin(a) * 0.138, 0.29 - L), WHITE, rot=(0, 0, a + R(90)), bevel=0.007))
    for k in range(6):                                                                                           # rosettes and strawberries round the top
        a = a_(k, 6) + 0.26; px, py = math.cos(a) * 0.1, math.sin(a) * 0.1
        if k % 2: ps += [cone(0.022, 0.028, (px, py, 0.31), WHITE, verts=8, rot_z=k * 20), cone(0.014, 0.02, (px, py, 0.322), WHITE, verts=8, rot_z=k * 20 + 22)]
        else: ps += [cone(0.022, 0.04, (px, py, 0.315), P("#d8203a", rough=0.25), verts=10, rot_z=k * 30), C(0.018, 0.006, (px, py, 0.3), P("#3a9a3a", rough=0.6), verts=6)]
    for k in range(40):                                                                                          # sprinkles, top and ledge
        if k < 26: r_, zz = rng.uniform(0, 0.08), 0.298
        else: r_, zz = rng.uniform(0.145, 0.17), 0.175
        a = rng.uniform(0, 2 * math.pi); ps.append(B((0.014, 0.004, 0.004), (math.cos(a) * r_, math.sin(a) * r_, zz), rng.choice(SPR), rot=(0, 0, rng.uniform(0, 3.1)), bevel=0))
    t = W.text("MOM", (0, -0.142, 0.222), 0.05, P("#c8304a", rough=0.3)); ps.append(t)                             # piped on the front
    cand = []
    for k in range(3):                                                                                           # striped candles, wicks, flames
        a = a_(k, 3) + R(90); cx, cy = math.cos(a) * 0.04, math.sin(a) * 0.04
        for j in range(4): ps.append(C(0.008, 0.018, (cx, cy, 0.306 + j * 0.018), WHITE if j % 2 else BLUE, verts=10))
        ps.append(C(0.0018, 0.01, (cx, cy, 0.38), P("#1a1410"), verts=4)); cand.append((cx, cy))
        if lit:
            ps += [cone(0.009, 0.03, (cx, cy, 0.385), P("#ff9a30", emit="#ff9a30", strength=8), verts=8, rot_z=0),
                   cone(0.005, 0.018, (cx, cy, 0.386), P("#fff0b0", emit="#fff0b0", strength=14), verts=8, rot_z=0)]
    for p_ in ps: p_.parent = root
    if lit: W.light("cakeL", "POINT", (0, 0, 0.42), hexc("#ffb050"), 3, 0.02).parent = root
    root.location = (x, y, z); root.rotation_euler = (0, 0, R(rot_z))
    return root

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
    royal_landscape(snow)

def royal_landscape(snow):
    """fill the land round the royal plateau (zaiyh: "a blue area for water, trees, big rocks, mountains... nothing too
    detailed, just to fill the space"): a lake under the east cliff, blocky trees, boulders, nearer mountains behind."""
    rng = random.Random(41); X0, X1, Y0, Y1 = -40, 260, 190, 390                              # the plateau's footprint
    LX, LY = 315.0, 300.0                                                                   # the lake, under the east cliff
    o = C(1, 0.1, (LX, LY, 0.0), P("#c8b88a", rough=0.9, noise=0.2), verts=28); o.scale = (52, 78, 1)          # sandy shore
    o = C(1, 0.1, (LX, LY, 0.06), P("#e8f0f6", rough=0.2) if snow else P("#3a78c0", rough=0.05), verts=28); o.scale = (46, 72, 1)   # water (ice in snow)
    o = C(1, 0.1, (LX + 6, LY - 8, 0.07), P("#2a5aa0", rough=0.05), verts=20); o.scale = (22, 34, 1)          # the deep middle
    for k in range(10):                                                                     # reeds at the shore
        a = rng.uniform(0, 2 * math.pi)
        for j in range(6): B((0.15, 0.15, rng.uniform(1.0, 1.8)), (LX + math.cos(a) * 47 + rng.uniform(-1.5, 1.5), LY + math.sin(a) * 73 + rng.uniform(-1.5, 1.5), 0.6), P("#6a7a3a"), bevel=0)
    def free(x, y, pad):   # off the plateau, the lake, the gate road and the gray town
        if X0 - pad < x < X1 + pad and Y0 - pad < y < Y1 + pad: return False
        if ((x - LX) / 56) ** 2 + ((y - LY) / 82) ** 2 < 1: return False
        if abs(x - GATE[0]) < 16 and y < Y0 + 2: return False
        return y > 90
    LEAF = [P(c, noise=0.25, rough=0.9) for c in (("#e8eef4", "#dfe6ee") if snow else ("#3e6a32", "#4a7a3a", "#2e5a2e", "#5a8a3a"))]
    TRUNK = P("#5a3e2a", noise=0.3)
    n = 0
    while n < 160:                                                                          # blocky trees: a trunk and two or three leaf blocks
        x, y = rng.uniform(X0 - 110, X1 + 140), rng.uniform(100, Y1 + 110)
        if not free(x, y, 6): continue
        n += 1; h = rng.uniform(3.5, 7.0); s = h * rng.uniform(0.55, 0.75)
        B((0.6, 0.6, h * 0.5), (x, y, h * 0.25), TRUNK, bevel=0.05)
        for j in range(rng.choice((2, 3))):
            w = s * (1 - j * 0.28); B((w, w * rng.uniform(0.85, 1.1), s * 0.5), (x + rng.uniform(-0.3, 0.3), y + rng.uniform(-0.3, 0.3), h * 0.5 + j * s * 0.42 + s * 0.2),
                                      rng.choice(LEAF), rot=(0, 0, R(rng.uniform(0, 90))), bevel=0.15)
    ROCK = [P(c, noise=0.35, rough=0.95) for c in ("#8a8a86", "#7a7a78", "#9a968e")]
    n = 0
    while n < 45:                                                                           # big boulders, heaped at the cliff foot and the lake
        x, y = (rng.uniform(X0 - 30, X1 + 30), rng.choice((Y0 - rng.uniform(4, 25), Y1 + rng.uniform(4, 25)))) if n % 3 else (LX + rng.uniform(-60, 60), LY + rng.uniform(-90, 90))
        if not free(x, y, 3): continue
        n += 1; sz = rng.uniform(2.0, 7.0)
        B((sz, sz * rng.uniform(0.7, 1.2), sz * rng.uniform(0.5, 0.9)), (x, y, sz * 0.25), rng.choice(ROCK), rot=(R(rng.uniform(-12, 12)), R(rng.uniform(-12, 12)), R(rng.uniform(0, 90))), bevel=sz * 0.18)
    rock, cap = P("#7e8494", noise=0.3), P("#f4f6fa", rough=0.7)
    for k in range(12):                                                                     # nearer mountains behind the royal city, green at the foot
        x = rng.uniform(X0 - 120, X1 + 200); y = rng.uniform(Y1 + 140, Y1 + 260); h = rng.uniform(70, 150); r = h * rng.uniform(0.9, 1.3)
        cone(r, h, (x, y, h / 2 - 3), rock, verts=6, rot_z=rng.uniform(0, 60))
        cone(r * 0.3, h * 0.3, (x, y, h * 0.85 - 3), cap, verts=6, rot_z=rng.uniform(0, 60))
        cone(r * 1.15, h * 0.22, (x, y, h * 0.11 - 3), LEAF[-1], verts=6, rot_z=rng.uniform(0, 60))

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
# ------------------------------------------------------------------ town life: horses, carriages, carts, market stalls, grass, the crowd
LOOK = "day"; CROWD = []          # CROWD: people the world wants on its streets; a set adds the ones near its cameras with populate()
def _grp(parts, x, y, z, yaw, name="grp"):
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    for p_ in parts: p_.parent = root
    root.location = (x, y, z); root.rotation_euler = (0, 0, R(yaw)); return root
def night(): return LOOK in ("night", "dusk")

def horse(x, y, z=0.0, yaw=0.0, coat="#7a4a2a", mane="#2a1a12", royal=False, head_down=False):
    """a blocky horse standing in harness, front -y before yaw (head_down: grazing / dozing)"""
    c, m, hoof = P(coat, rough=0.8), P(mane, rough=0.9), P("#2a2420", rough=0.6); ps = []
    ps.append(B((0.62, 1.55, 0.7), (0, 0, 1.25), c, bevel=0.12))                                         # barrel
    for sx in (-1, 1):
        for sy in (-1, 1):
            ps.append(B((0.18, 0.2, 0.95), (sx * 0.2, sy * 0.58, 0.55), c, bevel=0.03)); ps.append(B((0.2, 0.22, 0.12), (sx * 0.2, sy * 0.58, 0.06), hoof, bevel=0.02))
    hz = 1.35 if head_down else 1.85; hy = -1.05 if head_down else -0.95
    ps.append(B((0.32, 0.45, 0.85), (0, -0.78, 1.55 if not head_down else 1.3), c, rot=(R(-35 if not head_down else -70), 0, 0), bevel=0.06))   # neck
    ps.append(B((0.3, 0.62, 0.3), (0, hy - 0.2, hz), c, rot=(R(-20 if not head_down else -55), 0, 0), bevel=0.06))       # head
    ps.append(B((0.24, 0.18, 0.24), (0, hy - 0.5, hz - 0.12 - (0.25 if head_down else 0)), P("#3a2a22"), bevel=0.04))   # muzzle
    for sx in (-1, 1):
        ps.append(B((0.06, 0.06, 0.06), (sx * 0.16, hy - 0.05, hz + 0.08), P("#111111"), bevel=0))                     # eyes
        ps.append(B((0.07, 0.05, 0.16), (sx * 0.1, hy + 0.08, hz + 0.24), c, bevel=0.01))                              # ears
        ps.append(B((0.03, 0.12, 0.1), (sx * 0.17, hy - 0.06, hz + 0.08), P("#1a1a1a"), bevel=0))                      # blinkers
    ps.append(B((0.1, 0.5, 0.18), (0, -0.7, 1.95 if not head_down else 1.5), m, rot=(R(-35), 0, 0), bevel=0.02))      # mane
    ps.append(B((0.12, 0.14, 0.7), (0, 0.82, 1.05), m, rot=(R(18), 0, 0), bevel=0.03))                                 # tail
    strap = P("#3a2216" if not royal else "#7a1f24", rough=0.5); buckle = GOLD() if royal else P("#8a8a8a", rough=0.3)
    ps += [B((0.66, 0.1, 0.74), (0, -0.55, 1.25), strap, bevel=0.02), B((0.66, 0.1, 0.74), (0, 0.3, 1.25), strap, bevel=0.02),   # collar, girth
           B((0.06, 0.06, 0.06), (0.33, -0.55, 1.35), buckle, bevel=0)]
    if royal: ps += [B((0.7, 0.9, 0.06), (0, 0, 1.62), P("#f4efe4", rough=0.6), bevel=0.01), B((0.72, 0.92, 0.04), (0, 0, 1.6), GOLD(), bevel=0),
                     cone(0.06, 0.3, (0, hy + 0.05, hz + 0.35), P("#f4efe4"), verts=6, rot_z=0)]                       # saddle cloth, plume
    return _grp(ps, x, y, z, yaw, "horse")

def wheel(x, y, z, r, m, hub, axis_y=False):
    ps = [C(r, 0.1, (x, y, z), m, rot=(0, R(90), 0), verts=20), C(r * 0.82, 0.12, (x, y, z), P("#1a1410"), rot=(0, R(90), 0), verts=20),
          C(r * 0.18, 0.18, (x, y, z), hub, rot=(0, R(90), 0), verts=10)]
    for k in range(6): ps.append(B((0.05, 0.05, r * 1.6), (x, y, z), m, rot=(R(k * 30), 0, 0), bevel=0))
    return ps

def carriage(x, y, z=0.0, yaw=0.0, royal=True, horses=2, rng=None):
    """a carriage waiting at the kerb: royal (white and gold, crest, lanterns, driver's bench, two white horses) or a commoner's
    cart (planks, hay, sacks, one brown horse). Front -y before yaw; horses stand in the shafts ahead of it."""
    rng = rng or random.Random(int(x * 3 + y)); ps = []
    if royal:
        body, trim = P("#f4efe4", rough=0.4), GOLD()
        ps += [B((1.5, 2.2, 1.3), (0, 0, 1.55), body, bevel=0.15), B((1.6, 2.3, 0.12), (0, 0, 2.25), trim, bevel=0.04), B((1.3, 1.9, 0.35), (0, 0, 2.45), body, bevel=0.15),
               B((1.56, 2.26, 0.1), (0, 0, 0.92), trim, bevel=0.03)]
        for p_ in sun_crest(0.78, 0, 1.55, 0.22, rot=(R(90), 0, R(90))): ps.append(p_)
        for s in (-1, 1):
            ps += [B((0.04, 0.7, 0.6), (s * 0.76, -0.45, 1.75), WIN_GOLD() if night() else P("#2a3040", rough=0.1), bevel=0), B((0.06, 0.74, 0.06), (s * 0.77, -0.45, 2.07), trim, bevel=0),
                   C(0.08, 0.3, (s * 0.85, -1.05, 2.1), trim, verts=8), B((0.14, 0.14, 0.2), (s * 0.85, -1.05, 2.35), WIN_GOLD(), bevel=0.02)]   # windows, lanterns
        ps += [B((1.3, 0.5, 0.12), (0, -1.45, 1.45), body, bevel=0.03), B((1.3, 0.1, 0.5), (0, -1.25, 1.7), trim, bevel=0.02),   # driver's bench
               B((0.6, 0.3, 0.06), (0, 1.25, 0.5), trim, bevel=0.01), C(0.06, 0.5, (0, 0, 2.9), trim, verts=8), cone(0.12, 0.25, (0, 0, 3.25), trim, verts=8, rot_z=0)]
        for sx in (-1, 1):
            for sy, r_ in ((-0.75, 0.42), (0.75, 0.55)): ps += wheel(sx * 0.85, sy, r_, r_, P("#d9a93c", rough=0.3), GOLD())
        coat, mane = "#f2efe8", "#d8d4cc"
    else:
        W_ = P(rng.choice(("#6a5444", "#5a4a3a", "#7a6248")), rough=0.85, noise=0.3)
        ps += [B((1.5, 2.4, 0.12), (0, 0, 0.85), W_, bevel=0.02)]
        for s in (-1, 1): ps += [B((0.08, 2.4, 0.45), (s * 0.72, 0, 1.12), W_, bevel=0.01)]
        ps += [B((1.5, 0.08, 0.45), (0, 1.18, 1.12), W_, bevel=0.01)]
        for k in range(rng.randint(2, 5)): ps.append(B((0.5, 0.36, 0.42), (rng.uniform(-0.4, 0.4), rng.uniform(-0.7, 0.8), 1.12), P("#a8946a", rough=1.0, noise=0.3), rot=(0, 0, R(rng.uniform(-30, 30))), bevel=0.12))
        if rng.random() < 0.6: ps.append(B((1.2, 1.2, 0.5), (0, 0.3, 1.25), P("#c8b060", rough=1.0, noise=0.4), bevel=0.15))   # hay
        for s in (-1, 1): ps += wheel(s * 0.82, 0.1, 0.55, 0.55, W_, P("#3a3a3c"))
        horses = 1; coat, mane = rng.choice((("#7a4a2a", "#2a1a12"), ("#5a3a22", "#1a1410"), ("#8a7a6a", "#3a3028"), ("#3a2a22", "#141010")))
    for s in (-1, 1): ps.append(B((0.07, 2.4, 0.07), (s * (0.55 if horses == 2 else 0.4), -2.3, 1.1), P("#3a2216"), bevel=0))   # shafts
    root = _grp(ps, x, y, z, yaw, "carriage")
    yr = R(yaw); fx, fy = math.sin(yr), -math.cos(yr)                                      # the carriage's forward (-y turned by yaw)
    for k in range(horses):
        off = (k - (horses - 1) / 2) * 0.8; px, py = x + fx * 3.3 + math.cos(yr) * off, y + fy * 3.3 + math.sin(yr) * off
        horse(px, py, z, yaw, coat=coat, mane=mane, royal=royal, head_down=(not royal and rng.random() < 0.5))
    return root

STALL_GOODS = ("bread", "apples", "fish", "pots", "cloth", "flowers", "candles", "cabbage")
def market_stall(x, y, z=0.0, yaw=0.0, goods=None, stripes=("#c8402a", "#f2e8d2"), rng=None, sign=None):
    """a market stall, front -y before yaw: counter, posts, a striped awning, goods in crates and hung from the bar, a sign.
    At night (LOOK night/dusk) it is shut: a cloth over the goods and the front flap let down."""
    rng = rng or random.Random(int(x * 7 + y * 3)); goods = goods or rng.choice(STALL_GOODS); ps = []
    WD = P("#6a4e34", rough=0.8, noise=0.25)
    ps += [B((2.4, 0.9, 0.1), (0, 0, 0.95), WD, bevel=0.02), B((2.4, 0.08, 0.85), (0, -0.42, 0.5), WD, bevel=0.01)]
    for k in range(5): ps.append(B((0.03, 0.1, 0.8), (-1.0 + k * 0.5, -0.47, 0.5), P("#3a2a1e"), bevel=0))
    for sx in (-1, 1):
        for sy, hh in ((-1, 2.1), (1, 2.4)): ps.append(B((0.1, 0.1, hh), (sx * 1.15, sy * 0.42, hh / 2), WD, bevel=0.01))
    for k in range(8):                                                                    # striped awning, sloping to the front
        ps.append(B((0.34, 1.45, 0.04), (-1.2 + 0.17 + k * 0.34, -0.2, 2.25), P(stripes[k % 2], rough=0.8), rot=(R(14), 0, 0), bevel=0))
    for k in range(8): ps.append(cone(0.17, 0.22, (-1.2 + 0.17 + k * 0.34, -0.93, 1.98), P(stripes[k % 2], rough=0.8), verts=3, rot_z=0))   # scalloped edge
    if night():
        ps += [B((2.3, 0.85, 0.35), (0, 0, 1.15), P("#7a7060", rough=1.0, noise=0.3), bevel=0.12), B((2.4, 0.04, 1.2), (0, -0.95, 1.4), P(stripes[0], rough=0.9), bevel=0)]   # covered, flap down
    else:
        col = {"bread": "#b88a4a", "apples": "#c8302a", "fish": "#8a9aa8", "pots": "#8a5a40", "cloth": None, "flowers": None, "candles": "#f2ead8", "cabbage": "#6a9a4a"}[goods]
        for k in range(3):
            ps.append(B((0.6, 0.5, 0.25), (-0.75 + k * 0.75, 0.05, 1.12), WD, bevel=0.02))
            for j in range(6):
                c_ = col or rng.choice(FLOWERS if goods == "flowers" else ("#7a3a5a", "#3a5a8a", "#8a7a3a", "#5a7a5a"))
                if goods == "fish": ps.append(B((0.32, 0.1, 0.06), (-0.75 + k * 0.75 + rng.uniform(-0.15, 0.15), 0.05 + rng.uniform(-0.15, 0.15), 1.27 + j * 0.02), P(c_, rough=0.2), rot=(0, 0, rng.uniform(0, 3)), bevel=0.02))
                elif goods == "cloth": ps.append(B((0.5, 0.4, 0.05), (-0.75 + k * 0.75, 0.05, 1.27 + j * 0.05), P(c_, rough=0.9), bevel=0.01))
                elif goods == "candles": ps.append(C(0.035, 0.2, (-0.95 + k * 0.75 + (j % 3) * 0.12, -0.05 + (j // 3) * 0.15, 1.35), P(c_), verts=8))
                elif goods == "pots": ps.append(C(0.1, 0.18, (-0.92 + k * 0.75 + (j % 3) * 0.18, -0.05 + (j // 3) * 0.2, 1.34), P(c_, rough=0.7), verts=10))
                else: ps.append(B((0.12, 0.12, 0.12), (-0.92 + k * 0.75 + (j % 3) * 0.16, -0.05 + (j // 3) * 0.17, 1.3), P(c_, rough=0.6), bevel=0.05))
        ps.append(B((2.3, 0.04, 0.04), (0, -0.5, 2.0), WD, bevel=0))                     # the hanging bar: strings of onions, garlic, cloth
        for k in range(5): ps.append(B((0.12, 0.12, rng.uniform(0.3, 0.6)), (-0.9 + k * 0.45, -0.5, 1.7), P(rng.choice(("#c8a870", "#e8e0c8", "#8a5a3a", "#6a7a4a")), rough=0.9), bevel=0.04))
    sign = sign or goods.upper()
    ps += [B((1.1, 0.05, 0.32), (0, -0.98, 2.35), P("#efe4c8", rough=0.8), bevel=0.01)]
    root = _grp(ps, x, y, z, yaw, "stall")
    t = W.text(sign, (0, -1.01, 2.31), 0.15, P("#3a2a1e")); t.parent = root
    return root

def tufts(x0, x1, y0, y1, z, n, rng, cols=("#5a7a3a", "#6a8a40", "#4a6a32")):
    """clumps of grass and weeds: three thin blades each, scattered in a box"""
    for k in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); m = P(rng.choice(cols), rough=0.9); h = rng.uniform(0.15, 0.35)
        for j in range(3): cone(0.035, h * rng.uniform(0.7, 1.1), (x + rng.uniform(-0.06, 0.06), y + rng.uniform(-0.06, 0.06), z + h / 2), m, verts=3, rot_z=rng.uniform(0, 120)).rotation_euler[0] = R(rng.uniform(-15, 15))

def populate(cast, focus, radius=60.0, seed=7, limit=70, avoid=()):
    """put the world's crowd (CROWD) on the streets near a camera's focus (x, y); nearest first, at most `limit`;
    nobody within 4 m of a camera in `avoid` (x, y, ...), so no stranger's back of the head fills a shot"""
    ok = lambda p: math.hypot(p[1] - focus[0], p[2] - focus[1]) < radius and all(math.hypot(p[1] - c[0], p[2] - c[1]) > 4.0 for c in avoid)
    near = sorted((p for p in CROWD if ok(p)), key=lambda p: math.hypot(p[1] - focus[0], p[2] - focus[1]))[:limit]
    return extras(cast, near, seed=seed)

HEDGE = lambda: P("#3e6a32", noise=0.3, rough=0.9); HEDGE_D = lambda: P("#2e5428", noise=0.3, rough=0.9)
def topiary(x, y, z, h=3.0, kind=0):
    """a clipped royal tree: trunk and stacked green blocks (kind 0), a cone cypress (1) or a ball on a stem (2)"""
    C(0.15, h * 0.4, (x, y, z + h * 0.2), P("#5a3a26"), verts=8)
    if kind == 1: cone(h * 0.22, h * 0.95, (x, y, z + h * 0.55), HEDGE_D(), verts=8, rot_z=0)
    elif kind == 2: B((h * 0.4,) * 3, (x, y, z + h * 0.62), HEDGE(), bevel=h * 0.12); B((h * 0.24,) * 3, (x, y, z + h * 0.95), HEDGE(), bevel=h * 0.08)
    else:
        for k, s in enumerate((0.62, 0.48, 0.32)): B((h * s, h * s, h * 0.24), (x, y, z + h * (0.42 + k * 0.2)), HEDGE() if k % 2 == 0 else HEDGE_D(), rot=(0, 0, R(k * 20)), bevel=0.08)

def gold_lamp(x, y, z, h=3.2):
    C(0.08, h, (x, y, z + h / 2), GOLD_D(), verts=8); C(0.2, 0.3, (x, y, z + 0.15), GOLD(), verts=8)
    B((0.34, 0.34, 0.45), (x, y, z + h + 0.2), WIN_GOLD(), bevel=0.03); cone(0.3, 0.3, (x, y, z + h + 0.57), GOLD(), verts=4)

def front_garden(x, yf, w, z, rng):
    """the strip between a fine house and its street: low hedge with a gap, flower bed, topiary balls, a path, a lamp"""
    zg = z + 0.2; ye = yf - 2.2
    for s in (-1, 1):
        B((w / 2 - 0.7, 0.5, 0.55), (x + s * (w / 4 + 0.35), ye, zg + 0.27), HEDGE(), bevel=0.1)
        B((0.6, 0.6, 0.6), (x + s * (w / 2 - 0.1), ye, zg + 0.55), HEDGE_D(), bevel=0.2)                          # ball on the hedge end
    B((1.2, 2.0, 0.05), (x, yf - 1.1, zg + 0.02), P("#e8dcc4", rough=0.6), bevel=0)                                # path to the door
    for k in range(int(w / 0.45)):
        fx = x - w / 2 + 0.3 + k * 0.45
        if abs(fx - x) < 0.8: continue
        B((0.22, 0.22, 0.22), (fx, yf - 0.45, zg + 0.18), P(rng.choice(FLOWERS), rough=0.6), bevel=0.06)
        B((0.32, 0.32, 0.12), (fx, yf - 0.45, zg + 0.06), HEDGE(), bevel=0.03)
    if rng.random() < 0.5: gold_lamp(x + w / 2 - 0.2, ye - 0.6, zg)

def royal_grounds(rng):
    """the royal plateau dressed like a lived-in kingdom: paved streets with curbs, the avenue with clipped trees and a
    fountain plaza, formal gardens to the north (lawn stripes, parterres, cypress rows, a reflecting pool with gold
    statues, gazebos), orchards on the flanks and a balustrade round the cliff edge"""
    z = CITY_Z + 0.2; pave = T("worn_brick_path", 1.6, "#e2d6bc", 0.5); STONEW = TRIM()
    for gy in range(205, 330, 16):                                                       # streets in front of every row
        B((288, 4.4, 0.06), (110, gy - 9.2, z + 0.03), pave, bevel=0)
        for s in (-1, 1): B((288, 0.3, 0.16), (110, gy - 9.2 + s * 2.3, z + 0.08), STONEW, bevel=0.02)
        for xx in range(-13, 241, 28): gold_lamp(xx, gy - 9.2 - 2.5, z)
    B((11, 76, 0.07), (GATE[0], 229, z + 0.035), pave, bevel=0)                          # the avenue
    for yy in range(196, 262, 7):
        for s in (-1, 1): topiary(GATE[0] + s * 4.8, yy, z, h=3.0, kind=0)
    PX, PY = GATE[0], 268                                                                # fountain plaza
    C(14, 0.08, (PX, PY, z + 0.04), pave, verts=40)
    C(6.0, 0.8, (PX, PY, z + 0.4), STONEW, verts=32); C(5.6, 0.1, (PX, PY, z + 0.7), P("#5a8ac8", rough=0.05), verts=32)
    C(2.0, 1.6, (PX, PY, z + 1.4), STONEW, verts=24); C(2.6, 0.3, (PX, PY, z + 2.3), STONEW, verts=24); C(1.0, 1.4, (PX, PY, z + 3.1), STONEW, verts=16)
    C(1.4, 0.25, (PX, PY, z + 3.9), GOLD(), verts=16); sun_crest(PX, PY - 0.1, z + 5.2, 1.0)
    for k in range(8):                                                                   # water arcs: thin blue jets
        a = k * math.pi / 4; B((0.12, 0.12, 1.6), (PX + math.cos(a) * 1.6, PY + math.sin(a) * 1.6, z + 2.9), P("#bfe0ff", emit="#a0c8ff", strength=0.6, rough=0.05), rot=(math.sin(a) * R(-35), math.cos(a) * R(35), 0), bevel=0)
    for k in range(10):
        a = k * math.pi / 5; topiary(PX + math.cos(a) * 11.5, PY + math.sin(a) * 11.5, z, h=2.2, kind=2)
        B((1.6, 0.6, 0.5), (PX + math.cos(a) * 9, PY + math.sin(a) * 9, z + 0.25), STONEW, rot=(0, 0, a + R(90)), bevel=0.04)   # benches
    # north gardens
    for k in range(14): B((270, 4.0, 0.03), (110, 336 + k * 4.0, z + 0.015), P("#6f9a4a" if k % 2 else "#638c42", rough=0.9), bevel=0)   # mown stripes
    B((64, 9, 0.5), (110, 362, z + 0.1), STONEW, bevel=0.05); B((62, 7.6, 0.1), (110, 362, z + 0.32), P("#4a7ab8", rough=0.03), bevel=0)   # reflecting pool
    for k in range(9):
        for s in (-1, 1):
            xx = 82 + k * 7; yy = 362 + s * 6.2
            B((1.0, 1.0, 1.6), (xx, yy, z + 0.8), STONEW, bevel=0.04); B((0.5, 0.4, 1.4), (xx, yy, z + 2.3), GOLD(), bevel=0.05); B((0.45, 0.45, 0.45), (xx, yy, z + 3.2), GOLD(), bevel=0.08)   # gold statues
            topiary(xx + 3.5, yy + s * 2.0, z, h=5.0, kind=1)
    for cx in (20, 200):                                                                 # parterres: hedge squares, flower fill, a gazebo
        for i in range(3):
            for j in range(2):
                qx, qy = cx - 14 + i * 14, 346 + j * 22
                for (sx_, sy_, lx, ly) in ((0, -5, 10, 0.6), (0, 5, 10, 0.6), (-5, 0, 0.6, 10), (5, 0, 0.6, 10)): B((lx, ly, 0.7), (qx + sx_, qy + sy_, z + 0.35), HEDGE(), bevel=0.15)
                for k in range(16): B((1.2, 1.2, 0.25), (qx - 3 + (k % 4) * 2, qy - 3 + (k // 4) * 2, z + 0.12), P(rng.choice(FLOWERS), rough=0.6), bevel=0.15)
                topiary(qx, qy, z, h=2.4, kind=2)
        gx_, gy_ = cx, 381
        for k in range(8): a = k * math.pi / 4; C(0.25, 4.0, (gx_ + math.cos(a) * 3.2, gy_ + math.sin(a) * 3.2, z + 2.0), STONEW, verts=10)
        C(3.8, 0.4, (gx_, gy_, z + 0.2), STONEW, verts=24); C(3.8, 0.4, (gx_, gy_, z + 4.2), GOLD(), verts=24); cone(4.2, 2.6, (gx_, gy_, z + 5.7), P("#3a5aa8", rough=0.4), verts=24, rot_z=0)
    for x0 in (-34, 254):                                                                # orchards on the flanks
        for k in range(40):
            tx, ty = x0 + rng.uniform(-5, 5), rng.uniform(200, 385); topiary(tx, ty, z, h=rng.uniform(3.5, 5), kind=rng.choice((0, 0, 2)))
            if rng.random() < 0.5: B((0.2, 0.2, 0.2), (tx + rng.uniform(-0.8, 0.8), ty + rng.uniform(-0.8, 0.8), z + rng.uniform(2.2, 3.2)), P("#d8302a"), bevel=0.05)   # apples
    # life: a market ring round the fountain (commoners selling to the court), carriages waiting, servants and nobles about
    COMMON = ("gray_student_a", "gray_student_b", "mom", "dad"); ROYAL = ("gold_student_a", "gold_student_b")
    for k in range(10):
        a = k * math.pi / 5 + math.pi / 10; sx_, sy_ = PX + math.cos(a) * 16.5, PY + math.sin(a) * 16.5
        if abs(sx_ - PX) < 6 and sy_ < PY: continue                                      # keep the avenue open
        yaw = math.degrees(a) - 90                                                        # the stall's front (-y turned by yaw) faces the fountain
        market_stall(sx_, sy_, z, yaw, rng=rng, stripes=rng.choice((("#2a4a8c", "#f4efe4"), ("#7a1f24", "#f2e8d2"), ("#d9a93c", "#f4efe4"))))
        if not night():
            ia, oa = (sx_ - math.cos(a) * -0.6, sy_ - math.sin(a) * -0.6), (sx_ - math.cos(a) * 1.6, sy_ - math.sin(a) * 1.6)
            CROWD.append((rng.choice(COMMON), ia[0], ia[1], yaw, "talkHands", rng.choice(("grin", "neutralTalk", "worried")), z))   # seller behind the counter
            CROWD.append((rng.choice(COMMON + ROYAL[:1]), oa[0], oa[1], yaw + 180, rng.choice(("reachForward", "stand", "pointSide")), rng.choice(("smug", "neutralTalk", "deadpan")), z))
    for k in range(4): carriage(GATE[0] + (-2.8 if k % 2 else 2.8), 200 + k * 6.5, z, 180, royal=True, rng=rng)        # waiting on the avenue, facing the palace
    for gy in range(221, 330, 32):
        for k in range(2): carriage(rng.uniform(-10, 230), gy - 9.2 - 1.2, z, rng.choice((90, -90)), royal=rng.random() < 0.7, rng=rng)
    n = 20 if not night() else 5
    for k in range(n):                                                                    # three commoners for every royal
        tpl = rng.choice(ROYAL) if k % 4 == 0 else rng.choice(COMMON)
        if k % 9 == 0: tpl = "royal_guard"
        if rng.random() < 0.4: x, y = GATE[0] + rng.uniform(-4, 4), rng.uniform(195, 258)
        elif rng.random() < 0.5: a = rng.uniform(0, 2 * math.pi); x, y = PX + math.cos(a) * rng.uniform(8, 13), PY + math.sin(a) * rng.uniform(8, 13)
        else: x, y = rng.uniform(-15, 235), rng.choice(range(205, 330, 16)) - 9.2 + rng.uniform(-1.8, 1.8)
        pose = "stand" if tpl == "royal_guard" else rng.choice(("walk", "walk", "stand", "talkHands", "presentPlate", "wave"))
        face = "stern" if tpl == "royal_guard" else rng.choice(("smug", "laugh", "neutralTalk")) if tpl in ROYAL else rng.choice(("neutralTalk", "deadpan", "worried", "grin"))
        CROWD.append((tpl, x, y, rng.choice((0, 90, 180, -90)), pose, face, z))
    tufts(-38, 258, 192, 388, z, 260, rng, cols=("#5a8a3a", "#6a9a44", "#4a7a32", "#7aa84a"))
    for (x0, y0, x1, y1) in ((-40, 192, -40, 389), (260, 192, 260, 389), (-40, 389, 260, 389)):   # balustrade on the cliff edge
        L = math.hypot(x1 - x0, y1 - y0); ang = math.atan2(y1 - y0, x1 - x0); n = int(L / 3)
        B((L, 0.4, 0.2), ((x0 + x1) / 2, (y0 + y1) / 2, z + 1.1), STONEW, rot=(0, 0, ang), bevel=0.03)
        B((L, 0.5, 0.25), ((x0 + x1) / 2, (y0 + y1) / 2, z + 0.12), STONEW, rot=(0, 0, ang), bevel=0.03)
        for k in range(n + 1):
            t = k / n; B((0.5, 0.5, 1.0), (x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z + 0.6), STONEW, bevel=0.05)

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
    royal_grounds(rng)
    for s in (-1, 1): banner(GATE[0] + s * 4.2, 188.3, z + 11, 2.2, 6.5)
    # streets of fine houses: white and cream walls, gold and blue roofs, almost every window lit gold
    walls = [T("white_sandstone_bricks", 2.2, c, 0.5) for c in ("#f4ecd8", "#efe0c0", "#f6f0e6")]
    roofs = [GOLD(), P("#3a5aa8", rough=0.4), SLATE()]
    for gx in range(-20, 241, 14):
        for gy in range(205, 330, 16):
            if abs(gx - PALACE[0]) < 40 and abs(gy - PALACE[1]) < 34: continue
            if abs(gx - GATE[0]) < 7 and gy < 260: continue                                    # the avenue up from the gate
            if math.hypot(gx - GATE[0], gy - 268) < 19: continue                               # the fountain plaza
            h = rng.choice((7, 9, 11, 13)); w = rng.uniform(8, 11)
            hx_ = gx + rng.uniform(-1, 1); house(hx_, gy, w, 9, h, rng.choice(walls), rng.choice(roofs), lit=0.85, rng=rng, z=z, fine=(detail == "full"))
            front_garden(hx_, gy - 4.5, w, z, rng)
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
    cone(9.8, 8, (x, y, zt + 41.06), GOLD(), verts=32, rot_z=0)   # lifted: its base sat exactly on the glass top and the two flickered (z-fight, zaiyh 2026-12-11); C(0.25, 8, (x, y, zt + 49), GOLD(), verts=8)
    crystal(CRYSTAL, 7.0, glow=14.0, cracked=CRACKED)
    W.light("crystalL", "POINT", CRYSTAL, hexc("#ffe8a8"), 60000, 3.0)

def _glass():
    m = bpy.data.materials.new("crownGlass"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.8, 0.9, 1.0, 1); b.inputs["Roughness"].default_value = 0.05
    b.inputs["Transmission Weight"].default_value = 0.0; b.inputs["Alpha"].default_value = 0.35   # no refraction: the raytraced transmission was re-sampled each frame and everything seen through the crown shook (zaiyh 2026-12-11)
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
    if cracked:   # Ren's crack (zaiyh: "fix the crack"): a thin dark zigzag ON the front face (-y), with a white glow
        # along it and two short branches; every point is put on the faceted surface, so nothing floats or pokes out the tip
        from mathutils import Vector
        def surf(fx, fz):   # fx: across the face (-1..1 of its half-width), fz: height as a fraction of h from the centre
            zz = fz * h
            r = 0.22 * h * ((0.5 * h - zz) / (0.62 * h) if zz >= -0.12 * h else (zz + 0.5 * h) / (0.38 * h))
            return Vector((x + fx * r * 0.5, y - r * math.cos(math.radians(30)) - 0.004 * h, z + zz))
        DARK = P("#2a1a08", rough=0.6); LIT = P("#ffffff", emit="#ffffff", strength=3.0)
        def line(p0, p1, w, m, push=0.0):
            d = p1 - p0; o = B((w, w * 0.5, d.length + w * 0.5), tuple((p0 + p1) / 2 + Vector((0, -push, 0))), m, bevel=0)
            o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); return o
        main = [(0.0, 0.36), (0.35, 0.24), (-0.25, 0.09), (0.3, -0.05), (-0.1, -0.2), (0.15, -0.32)]
        pts = [surf(*q) for q in main]
        for p0, p1 in zip(pts, pts[1:]):
            line(p0, p1, 0.022 * h, LIT); line(p0, p1, 0.009 * h, DARK, push=0.003 * h)   # the glow behind, the dark line on top
        for i, q in ((2, (-0.65, 0.0)), (3, (0.7, -0.13))):                              # branches
            p0, p1 = pts[i], surf(*q); line(p0, p1, 0.014 * h, LIT); line(p0, p1, 0.006 * h, DARK, push=0.003 * h)

# ------------------------------------------------------------------ the gray streets (Ordinaries), downhill south
def gray_streets(detail="far"):
    rng = random.Random(33)
    walls = [GRAY_WALL(), GRAY_WOOD(), T("worn_plaster_wall", 2.5, "#8e8a82", 0.6)]
    roofs = [P("#5a5550", noise=0.3), P("#6a5e50", noise=0.3), T("roof_slates_02", 2.0, "#55565c", 0.6)]
    full = detail == "full"; COMMON = ("gray_student_a", "gray_student_b", "mom", "dad"); lanes = (-106, -130, -154)
    MOODS = ("neutralTalk", "deadpan", "grin", "worried", "gloomy", "neutralTalk", "laugh")
    for gx in range(-93, 94, 11):
        for gy in range(-100, -185, -12):
            if abs(gx) < 9: continue                                                           # Ren's lane (row houses below)
            if math.hypot(gx - HUT[0], gy - HUT[1]) < 12: continue                             # the hut's yard
            if gy < -178 and abs(gx - HUT[0]) < 18: continue                                   # open ground across the lane from the hut (room for the cameras)
            h = rng.choice((4.5, 5.5, 6.5)); w = rng.uniform(6.5, 9); hx_ = gx + rng.uniform(-0.8, 0.8)
            face = 180 if ((-100 - gy) // 12) % 2 else 0                                        # rows face each other in pairs across a lane
            near = full and abs(gx) <= 62 and gy >= -172
            house(hx_, gy, w, 7, h, rng.choice(walls), rng.choice(roofs), rot_z=R(face + rng.uniform(-3, 3)),
                  lit=0.25 if not night() else 0.5, rng=rng, poor=True, door=rng.choice(("#5a4e42", "#4a4640", "#6a5a48")), fine=near)
            if not near: continue
            fy = gy - 3.5 if face == 0 else gy + 3.5; out = -1 if face == 0 else 1               # the front wall, and which way the lane is
            tufts(hx_ - w / 2, hx_ + w / 2, fy + out * 0.05, fy + out * 0.35, 0.0, 6, rng)
            if rng.random() < 0.35 and not (gy in (-124, -136) and abs(gx) < 32):              # a stall at the house front
                sx_ = hx_ - w / 4 - 0.2; sy_ = fy + out * 0.6
                market_stall(sx_, sy_, 0, 0 if face == 0 else 180, rng=rng, stripes=rng.choice((("#7a6a5a", "#c8c0b0"), ("#6a7a8a", "#d0ccc0"), ("#8a5a4a", "#d8d0c0"))))
                if not night():
                    CROWD.append((rng.choice(COMMON), sx_, sy_ - out * 0.55, 0 if face == 0 else 180, rng.choice(("talkHands", "stand", "presentPlate")), rng.choice(MOODS)))   # the seller behind the counter
                    for c_ in range(rng.randint(1, 2)): CROWD.append((rng.choice(COMMON), sx_ + rng.uniform(-0.8, 0.8), sy_ + out * 1.4, 180 if face == 0 else 0, rng.choice(("reachForward", "stand", "talkHands")), rng.choice(MOODS)))
    for side in (-1, 1):                                                                       # Ren's lane: narrow row houses facing it on both sides
        y = -101.0
        while y > -168:
            if any(abs(y - l) < 4.5 for l in lanes): y -= 1.0; continue
            w = rng.uniform(4.2, 5.4); h = rng.choice((4.5, 5.5, 6.5, 7.5))
            house(side * 6.6, y - w / 2, w, 5.0, h, rng.choice(walls), rng.choice(roofs), rot_z=R(-90 * side), lit=0.25 if not night() else 0.5, rng=rng, poor=True,
                  door=rng.choice(("#5a4e42", "#4a4640", "#6a5a48")), fine=full, chimney=rng.random() < 0.6)
            if full: tufts(side * 4.35, side * 4.05, y - w, y, 0.0, 5, rng)
            y -= w + 0.15
    if not full: return
    for l in lanes:                                                                            # carts waiting, grass in the ruts, people about
        for k in range(3):
            cx = rng.choice((-1, 1)) * rng.uniform(14, 60)
            if l == -130 and abs(cx) < 32: continue
            carriage(cx, l + rng.choice((-1.2, 1.2)), 0, rng.choice((90, -90)), royal=False, rng=rng)
        tufts(-90, 90, l - 2.4, l + 2.4, 0.0, 160, rng, cols=("#5a6a3a", "#6a7a40", "#4a5a32", "#7a7a4a"))
        for k in range(5 if not night() else 2):
            x = rng.uniform(-60, 60)
            if abs(x) < 6: continue
            CROWD.append((rng.choice(COMMON), x, l + rng.uniform(-1.6, 1.6), rng.choice((90, -90, 0, 180)), rng.choice(("walk", "walk", "stand", "talkHands", "presentPlate", "wave")), rng.choice(MOODS)))
    for k in range(5 if not night() else 1):                                                   # Ren's lane
        CROWD.append((rng.choice(COMMON), rng.uniform(-2.5, 2.5), rng.uniform(-165, -102), rng.choice((0, 180, 90, -90)), rng.choice(("walk", "walk", "stand", "talkHands")), rng.choice(MOODS)))
    tufts(-3.8, 3.8, -168, -102, 0.0, 90, rng, cols=("#5a6a3a", "#6a7a40", "#4a5a32"))
    if not night(): CROWD.extend([("royal_guard", 3.0, -104.0, 0, "stand", "stern"), ("royal_guard", -3.0, -104.0, 0, "stand", "stern")])   # the decree's watchmen at the lane mouth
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
# zaiyh's hair kit (assets/roblox/hair/library): students each get their own style, girls (skirt templates) from GIRL_HAIR.
# Left out: the main cast's hairs, scarf rigs (the Yujis), and fits that read wrong on the sheet (Nobara, Toji, Muzan).
GIRL_HAIR = ["CuteGirl", "Emo", "EmoGirl", "Fall", "Girl", "Head", "McdonaldsNekoWorker", "Me", "Mom2", "NameItAnythingYouWant",
             "NekoGirl", "Npc", "RSix", "Slay", "Spiderman", "StrawberryGirl", "VeronRemio", "White", "hairttt", "hdsds", "hdsds2",
             "hdsds3", "hdsds4", "hdsds5", "hg"]
NOT_EXTRA_HAIR = {"StudentGojoSatoruModel", "KidGojoSatoruModel", "Purple", "Mom", "Michi", "Nanami", "Levi", "AwakenedYujiItadoriModel",
                  "ShibuyaYujiItadoriModel", "UniformYujiItadoriModel", "YujiRyomenSukunaModel", "Nobara", "Toji", "Muzan"}
_DECKS = {}
def _next_hair(girl):
    """the next style from a shuffled deck, so no style repeats until the whole kit is used"""
    import json, os
    lib = json.load(open(os.path.join(os.path.dirname(__file__), "..", "..", "..", "assets", "roblox", "hair", "library", "hair.json")))
    d = _DECKS.setdefault(girl, [])
    if not d:
        d += [n for n in sorted(lib) if (n in GIRL_HAIR) == girl and n not in NOT_EXTRA_HAIR]; random.Random(7 + girl).shuffle(d)
    return dict(lib[d.pop()])

def extras(cast, people, seed=1):
    """background people from the cast's template extras (gold_student_a/b, gray_student_a/b, royal_guard...),
    each with its own skin, hairstyle and hair colour so nobody is a clone. people: (template, x, y, yaw, pose, face[, z])"""
    import copy, r6
    rng = random.Random(seed); made = []
    for i, p in enumerate(people):
        tpl, x, y, yaw, pose, face = p[:6]; z = p[6] if len(p) > 6 else 0.0; seat = p[7] if len(p) > 7 else None
        if tpl not in cast: continue
        sp = copy.deepcopy(cast[tpl]); sp["skin"] = rng.choice(SKINS)
        if "student" in tpl: sp["hair"] = {"roblox": [_next_hair(sp["outfit"]["legs"].get("style") == "skirt")]}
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
    """build the shared world; set scripts call this first, then dress their own patch of it (and populate() its crowd)"""
    global LOOK; LOOK = look; CROWD.clear()
    sun = sky(look); ground(snow)
    if academy_d: academy(academy_d, snow); academy_lane()
    if city: royal_city(city)
    if gray: gray_streets(gray)
    if road: city_road(road)
    return sun

