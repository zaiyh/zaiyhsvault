"""Beast Train furniture, built in Blender (zaiyh 2026-12-17: "start making the models in blender, I'm not impressed" with the
Fortnite library pieces). Victorian mansion set first. Every model: origin bottom centre, front faces +Y, sizes in cm,
bevelled edges, turned legs (lathe), soft cushions (subdivided), its own collision boxes (UCX_).
blender -b -P furniture_kit.py -- <out dir> [preview] [names...]
  preview: renders a contact sheet <out>/preview.png instead of exporting FBX"""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector
A = sys.argv[sys.argv.index("--") + 1:]; OUT = A[0]; PREVIEW = "preview" in A; ONLY = [a for a in A[1:] if a != "preview"]
S = .01                                                                   # cm -> blender metres
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- materials (procedural for the look check; baked for UEFN later)
def mat(name, col, rough=.5, metal=0, kind=None, col2=None, scale=6):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if kind == "wood":                                                    # grain: stretched noise driving a dark/light ramp
        tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (scale, scale * .12, scale)
        n = nt.nodes.new("ShaderNodeTexWave"); n.wave_type = "BANDS"; n.bands_direction = "Y"; n.inputs["Scale"].default_value = 3; n.inputs["Distortion"].default_value = 9; n.inputs["Detail"].default_value = 6
        r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = (*col, 1); r.color_ramp.elements[1].color = (*(col2 or [c * 1.7 for c in col]), 1)
        nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs[0]); nt.links.new(n.outputs["Fac"], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Base Color"])
    elif kind == "fabric" or kind == "stone":
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 40 if kind == "fabric" else 6; n.inputs["Detail"].default_value = 8
        r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = (*[c * .7 for c in col], 1); r.color_ramp.elements[1].color = (*(col2 or [min(1, c * 1.3) for c in col]), 1)
        nt.links.new(n.outputs["Fac"], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Base Color"])
        if kind == "fabric": b.inputs["Sheen Weight"].default_value = .6
    else: b.inputs["Base Color"].default_value = (*col, 1)
    return m
TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "furniture_tex")
REP = {}                                                                  # material name -> cm per texture repeat (box UVs)
def tmat(name, key, rep, rough=None):
    """Photo-textured material (CC0, recoloured by furniture_tex.py): diffuse + normal + roughness, exported into the FBX."""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; REP[name] = rep
    def tex(k, cs="sRGB"):
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.join(TEX, f"{key}_{k}.jpg")); t.image.colorspace_settings.name = cs; return t
    nt.links.new(tex("diff").outputs[0], b.inputs["Base Color"]); nt.links.new(tex("rough", "Non-Color").outputs[0], b.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tex("nor", "Non-Color").outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    return m
M = {}
def mats():
    M.update(wood=tmat("M_F_OldWood", "oldwood", 110), wood2=tmat("M_F_Walnut", "walnut", 90), velvet=tmat("M_F_Velvet", "velvet", 45),
             leather=tmat("M_F_Leather", "leather", 70), linen=tmat("M_F_Linen", "linen", 45), marble=tmat("M_F_Stone", "stone", 120),
             rust=tmat("M_F_Rust", "rust", 90), enamel=tmat("M_F_Enamel", "enamel", 80), vinyl=tmat("M_F_Vinyl", "vinyl", 60), steel=tmat("M_F_Steel", "steel", 80),
             brass=mat("M_F_Brass", (.75, .52, .2), .3, 1), iron=mat("M_F_Iron", (.05, .05, .05), .5, 1), black=mat("M_F_Soot", (.02, .02, .02), .9),
             glass=mat("M_F_Glass", (.05, .07, .08), .05, .2), paper=mat("M_F_Paper", (.85, .8, .68), .8), ember=mat("M_F_Ember", (1, .25, .03), .5),
             **{f"book{i}": mat(f"M_F_Book{i}", c, .7, kind="fabric") for i, c in enumerate([(.25, .03, .03), (.03, .1, .05), (.05, .06, .2), (.3, .2, .08), (.12, .08, .06), (.4, .32, .2)])})
    M["ember"].node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, .3, .05, 1)
    M["ember"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6

# ---------------------------------------------------------------- shape helpers (all in cm)
PARTS = []; COLL = []
def _obj(name, bm, m):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); PARTS.append(o); return o
def cube(x0, y0, z0, x1, y1, z1, m, bev=1.0, seg=2, col=False):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0 + z1) / 2 + v.co.z * (z1 - z0))) * S
    o = _obj("c", bm, m)
    if bev: md = o.modifiers.new("b", "BEVEL"); md.width = min(bev, (x1 - x0) / 2.1, (y1 - y0) / 2.1, (z1 - z0) / 2.1) * S; md.segments = seg; md.limit_method = "ANGLE"
    if col: COLL.append((x0, y0, z0, x1, y1, z1))
    return o
def cushion(x0, y0, z0, x1, y1, z1, m, soft=.35, sag=0):
    o = cube(x0, y0, z0, x1, y1, z1, m, bev=min(x1 - x0, y1 - y0, z1 - z0) * soft, seg=4)
    sd = o.modifiers.new("s", "SUBSURF"); sd.levels = 1; sd.render_levels = 1
    if sag:                                                               # the middle of a used seat dips
        for v in o.data.vertices:
            if v.co.z > (z0 + z1) / 2 * S: v.co.z -= sag * S * max(0, 1 - abs(v.co.x / S - (x0 + x1) / 2) / ((x1 - x0) / 2)) * max(0, 1 - abs(v.co.y / S - (y0 + y1) / 2) / ((y1 - y0) / 2))
    return o
def lathe(x, y, prof, m, seg=20, axis="Z", rot=None):
    """Turned piece from a (radius, height) profile, standing at (x, y)."""
    bm = bmesh.new(); vs = [bm.verts.new((r * S, 0, z * S)) for r, z in prof]
    es = [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
    bmesh.ops.spin(bm, geom=vs + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=math.tau, steps=seg, use_merge=True)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    o = _obj("l", bm, m)
    if rot: o.rotation_euler = rot
    o.location = (x * S, y * S, 0) if not rot else o.location; return o
def leg(x, y, h, r=3.2, m=None, style="turned"):
    if style == "turned":
        p = [(0, 0), (r * .8, 0), (r * .9, 2), (r * .55, 5), (r * .6, h * .3), (r, h * .38), (r * .7, h * .45), (r * .75, h * .7), (r * 1.15, h * .82), (r * 1.15, h), (0, h)]
    elif style == "bun": p = [(0, 0), (r * .9, 0), (r * 1.2, h * .5), (r * .9, h), (0, h)]
    else: p = [(0, 0), (r * .7, 0), (r, h), (0, h)]                         # tapered
    return lathe(x, y, p, m or M["wood"])
def cyl(x0, y0, z0, x1, y1, z1, r, m, seg=16):
    """Cylinder between two points."""
    a, b = Vector((x0, y0, z0)) * S, Vector((x1, y1, z1)) * S; d = b - a
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r * S, radius2=r * S, depth=d.length)
    o = _obj("y", bm, m); o.location = (a + b) / 2; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); return o
def knob(x, y, z, m=None, r=1.6):
    o = lathe(0, 0, [(0, 0), (r * .5, 0), (r * .5, r * .8), (r, r * 1.3), (r * .6, r * 2), (0, r * 2)], m or M["brass"], seg=12)
    o.rotation_euler = (-math.pi / 2, 0, 0); o.location = (x * S, y * S, z * S); return o
def panel(x0, x1, z0, z1, y, m, frame=5, depth=1.6):
    """Raised panel on a front at y (facing +Y): frame rails + sunken field + raised centre."""
    cube(x0, y, z0, x1, y + depth, z0 + frame, m, .6); cube(x0, y, z1 - frame, x1, y + depth, z1, m, .6)
    cube(x0, y, z0, x0 + frame, y + depth, z1, m, .6); cube(x1 - frame, y, z0, x1, y + depth, z1, m, .6)
    cube(x0 + frame + 2, y, z0 + frame + 2, x1 - frame - 2, y + depth * .8, z1 - frame - 2, m, 1.2, 3)
def moulding(x0, x1, y0, y1, z, h, m, out=4):
    """Stepped crown/base moulding round a box footprint."""
    for k, (o, dz) in enumerate(((0, 0), (out * .5, h * .35), (out, h * .7))):
        cube(x0 - o, y0 - o, z + dz, x1 + o, y1 + o, z + dz + h * .35, m, .8)

# ---------------------------------------------------------------- models (front = +Y)
def bed():
    W, Lg = 170, 215; y0, y1 = -Lg / 2, Lg / 2                                 # headboard at -Y
    for x in (-W / 2, W / 2):
        lathe(x, y0, [(0, 0), (5, 0), (5, 8), (4, 12), (4, 120), (5.5, 126), (4, 132), (4.5, 150), (3, 156), (4, 160), (0, 168)], M["wood"])
        lathe(x, y1, [(0, 0), (5, 0), (5, 8), (4, 12), (4, 72), (5.5, 78), (4, 84), (3, 90), (4, 94), (0, 100)], M["wood"])
    cube(-W / 2, y0 - 3, 40, W / 2, y0 + 3, 128, M["wood"], 1, col=True); panel(-W / 2 + 8, -8, 52, 118, y0 + 3, M["wood"]); panel(8, W / 2 - 8, 52, 118, y0 + 3, M["wood"])
    cube(-W / 2 + 4, y0 - 4, 128, W / 2 - 4, y0 + 4, 140, M["wood"], 2)                               # crest rail
    cube(-W / 2, y1 - 3, 30, W / 2, y1 + 3, 78, M["wood"], 1, col=True); panel(-W / 2 + 8, W / 2 - 8, 38, 72, y1 + 3, M["wood"])
    for x in (-W / 2 + 2, W / 2 - 8): cube(x, y0, 28, x + 6, y1, 44, M["wood"], 1)                  # side rails
    cube(-W / 2, y0, 28, W / 2, y1, 44, M["wood"], 0, col=True)
    cushion(-W / 2 + 6, y0 + 4, 40, W / 2 - 6, y1 - 4, 62, M["linen"], .25)                         # mattress
    cushion(-W / 2 + 2, y0 + 55, 58, W / 2 - 2, y1 + 2, 66, M["velvet"], .3, sag=2)                 # cover, folded back
    cushion(-W / 2 + 3, y0 + 50, 50, W / 2 - 3, y0 + 64, 70, M["velvet"], .5)                       # the fold
    for x in (-38, 38): cushion(x - 34, y0 + 10, 62, x + 34, y0 + 46, 78, M["linen"], .5, sag=3)    # pillows
def nightstand():
    cube(-24, -21, 60, 24, 21, 64, M["wood2"], 1.2, col=True)
    cube(-21, -19, 12, 21, 18, 60, M["wood2"], .8)
    cube(-19, 18, 40, 19, 20, 57, M["wood2"], .8); knob(0, 20, 48.5)                                 # drawer
    cube(-19, 18, 16, 19, 19, 37, M["wood2"], .5); panel(-17, 17, 17, 36, 18.5, M["wood2"], 3, 1)    # cupboard door
    knob(12, 20, 27, r=1.2)
    for x in (-19, 19):
        for y in (-17, 17): leg(x, y, 12, 2.4, M["wood2"], "bun")
    lathe(6, -4, [(0, 64), (4, 64), (4, 65), (1, 67), (1, 76), (3, 77), (3, 78), (0, 78)], M["brass"])  # candlestick
    cyl(6, -4, 78, 6, -4, 92, 1.1, M["linen"], 10); cube(-14, -8, 64, -2, 8, 67, M["book1"], .3)
def wardrobe():
    W, D, H = 150, 58, 222
    cube(-W / 2, -D / 2, 12, W / 2, D / 2, H - 16, M["wood"], 1, col=True)
    moulding(-W / 2, W / 2, -D / 2, D / 2, H - 16, 16, M["wood"])
    cube(-W / 2 - 3, -D / 2 - 3, 4, W / 2 + 3, D / 2 + 3, 14, M["wood"], 1)
    for x in (-W / 2 + 6, W / 2 - 6): leg(x, D / 2 - 6, 5, 4, M["wood"], "bun")
    for sx in (-1, 1):                                                       # two doors, two raised panels each
        a, b = (-W / 2 + 5, -1) if sx < 0 else (1, W / 2 - 5)
        cube(a, D / 2, 20, b, D / 2 + 1.5, H - 22, M["wood"], .6)
        panel(a + 6, b - 6, 112, H - 30, D / 2 + 1.5, M["wood"], 5, 1.4); panel(a + 6, b - 6, 28, 104, D / 2 + 1.5, M["wood"], 5, 1.4)
        knob(sx * 5, D / 2 + 3, 110); cube(sx * 5 - .6, D / 2 + 1.5, 100, sx * 5 + .6, D / 2 + 2.5, 120, M["brass"], .2)
    cube(-W / 2 + 10, D / 2, H - 15, W / 2 - 10, D / 2 + 3, H - 6, M["wood"], .5)                      # frieze
def sofa():
    W, D = 220, 92
    cube(-W / 2 + 6, -D / 2 + 4, 14, W / 2 - 6, D / 2 - 4, 40, M["leather"], 3, col=True)
    for sx in (-1, 1):                                                       # rolled arms
        x = sx * (W / 2 - 13); cube(x - 13, -D / 2 + 2, 14, x + 13, D / 2, 62, M["leather"], 4, col=True)
        cyl(x, -D / 2 + 2, 66, x, D / 2 + 1, 66, 15, M["leather"], 20)
        lathe(x, D / 2 + 1, [(0, 0), (15, 0), (14, 2), (0, 2)], M["leather"], 20, rot=(math.pi / 2, 0, 0)).location = (x * S, (D / 2 + 1) * S, 66 * S)
    cushion(-W / 2 + 24, -D / 2 + 2, 40, W / 2 - 24, -D / 2 + 26, 98, M["leather"], .3)               # tufted back
    for k in range(-3, 4):
        for z in (58, 78): cube(k * 24 - 1.2, -D / 2 + 25, z - 1.2, k * 24 + 1.2, -D / 2 + 27.5, z + 1.2, M["brass"], .4)
    for k in (-1, 0, 1): cushion(k * 58 - 28, -D / 2 + 24, 38, k * 58 + 28, D / 2 - 2, 52, M["leather"], .35, sag=2)
    for sx in (-1, 1):
        for y in (-D / 2 + 8, D / 2 - 8): leg(sx * (W / 2 - 10), y, 14, 3.4, M["wood"], "bun")
def armchair():
    W, D = 92, 90
    cube(-W / 2 + 8, -D / 2 + 6, 16, W / 2 - 8, D / 2 - 4, 40, M["velvet"], 3, col=True)
    cushion(-W / 2 + 14, -D / 2 + 4, 40, W / 2 - 14, -D / 2 + 22, 118, M["velvet"], .3)               # back
    for sx in (-1, 1):
        x = sx * (W / 2 - 9); cube(x - 9, -D / 2 + 4, 16, x + 9, D / 2 - 2, 62, M["velvet"], 4, col=True)
        cushion(x - 10, -D / 2 + 2, 62, x + 10, -D / 2 + 40, 112, M["velvet"], .35)                    # wings
        cyl(x, -D / 2 + 30, 64, x, D / 2, 64, 9, M["velvet"], 18)
    cushion(-W / 2 + 18, -D / 2 + 20, 38, W / 2 - 18, D / 2 - 2, 52, M["velvet"], .35, sag=2)
    for sx in (-1, 1):
        for y in (-D / 2 + 9, D / 2 - 7): leg(sx * (W / 2 - 10), y, 16, 3, M["wood"], "tapered")
def coffee():
    cube(-62, -36, 40, 62, 36, 45, M["wood2"], 1.5, col=True); cube(-56, -30, 32, 56, 30, 40, M["wood2"], .8)
    for sx in (-1, 1):
        for sy in (-1, 1): leg(sx * 54, sy * 28, 32, 3, M["wood2"])
    cube(-52, -26, 10, 52, 26, 13, M["wood2"], .8)
    for k in range(3): cube(-30 + k * 2, -12 + k, 45 + k * 3, -6 + k * 2, 6 + k, 48 + k * 3, M[f"book{k}"], .4)
    lathe(28, 8, [(0, 45), (5, 45), (4, 47), (1.5, 49), (1.5, 58), (3, 59), (0, 60)], M["brass"])
def fireplace():
    W, D = 190, 52
    cube(-W / 2 - 10, -D / 2, 0, W / 2 + 10, D / 2 + 30, 8, M["marble"], 1, col=True)                  # hearth
    for sx in (-1, 1):                                                       # pilasters
        x = sx * (W / 2 - 18); cube(x - 18, -D / 2, 8, x + 18, D / 2, 112, M["marble"], 1, col=True)
        cube(x - 14, D / 2, 18, x + 14, D / 2 + 2, 104, M["marble"], .8); cube(x - 20, -D / 2, 8, x + 20, D / 2 + 3, 18, M["marble"], 1)
    cube(-W / 2 + 36, -D / 2, 86, W / 2 - 36, D / 2, 112, M["marble"], 1, col=True)                    # lintel
    cube(-30, D / 2, 92, 30, D / 2 + 2, 106, M["marble"], .8)                                           # keystone panel
    moulding(-W / 2 - 4, W / 2 + 4, -D / 2, D / 2 + 2, 112, 12, M["marble"]); cube(-W / 2 - 12, -D / 2, 124, W / 2 + 12, D / 2 + 8, 128, M["marble"], 1)
    cube(-W / 2 + 36, -D / 2, 8, W / 2 - 36, D / 2 - 14, 86, M["black"], 0)                             # firebox
    cube(-48, 0, 8, 48, 20, 12, M["iron"], .5)                                                          # grate
    for k in range(6): cyl(-40 + k * 16, 2, 12, -40 + k * 16, 2, 26, 1.2, M["iron"], 8)
    cyl(-34, 8, 16, 30, 14, 18, 6, M["wood"], 10); cyl(-26, 16, 18, 36, 6, 16, 5.5, M["wood"], 10); cyl(-20, 10, 26, 22, 12, 27, 5, M["wood"], 10)
    cube(-36, 4, 12, 36, 18, 15, M["ember"], 1)
    for x in (-70, 70): lathe(x, 0, [(0, 128), (5, 128), (4, 130), (1.5, 133), (1.5, 146), (3.5, 148), (0, 149)], M["brass"]); cyl(x, 0, 149, x, 0, 162, 1.2, M["linen"], 10)
    clock = cube(-14, -6, 128, 14, 8, 152, M["wood"], 2); cyl(0, 8.5, 142, 0, 9.5, 142, 9, M["paper"], 24)
def bookshelf():
    W, D, H = 120, 38, 230; R = random.Random(4)
    cube(-W / 2, -D / 2, 0, -W / 2 + 4, D / 2, H - 14, M["wood"], .8, col=True); cube(W / 2 - 4, -D / 2, 0, W / 2, D / 2, H - 14, M["wood"], .8, col=True)
    cube(-W / 2, -D / 2, 0, W / 2, -D / 2 + 2, H - 14, M["wood"], 0, col=True); cube(-W / 2, -D / 2, 0, W / 2, D / 2, 10, M["wood"], .8)
    moulding(-W / 2, W / 2, -D / 2, D / 2, H - 14, 14, M["wood"])
    for k in range(5):
        z = 10 + k * 42; cube(-W / 2 + 4, -D / 2 + 2, z, W / 2 - 4, D / 2, z + 3, M["wood"], .5)
        x = -W / 2 + 6
        while x < W / 2 - 10:
            w = R.uniform(3, 7); h = R.uniform(24, 36); d = R.uniform(18, 26)
            if R.random() < .08: x += R.uniform(6, 14); continue                                       # gaps
            if R.random() < .06 and x < W / 2 - 40:                                                    # a stack lying flat
                for q in range(R.randint(2, 4)): cube(x, -D / 2 + 4, z + 3 + q * 5, x + h, -D / 2 + 4 + d, z + 8 + q * 5, M[f"book{R.randrange(6)}"], .4)
                x += h + 2; continue
            cube(x, -D / 2 + 4, z + 3, x + w, -D / 2 + 4 + d, z + 3 + h, M[f"book{R.randrange(6)}"], .4); x += w + .3
def dining():
    W, D = 240, 105
    cube(-W / 2, -D / 2, 72, W / 2, D / 2, 77, M["wood"], 1.5, col=True); cube(-W / 2 + 8, -D / 2 + 8, 62, W / 2 - 8, D / 2 - 8, 72, M["wood"], .8)
    for x in (-W / 2 + 14, 0, W / 2 - 14):
        for sy in (-1, 1): leg(x, sy * (D / 2 - 14), 62, 4.2, M["wood"])
    for x in (-70, 70): lathe(x, 0, [(0, 77), (7, 77), (6, 79), (2, 82), (2, 104), (4, 106), (0, 108)], M["brass"]); cyl(x, 0, 108, x, 0, 124, 1.3, M["linen"], 10)
    cube(-90, -14, 77, 90, 14, 77.4, M["linen"], 0)                                                     # runner
def chair():
    cushion(-22, -20, 44, 22, 22, 52, M["velvet"], .3)
    cube(-23, -22, 40, 23, 23, 45, M["wood"], .8, col=True)
    for sx in (-1, 1): leg(sx * 19, 19, 40, 2.4, M["wood"]); cube(sx * 19 - 2.2, -21, 0, sx * 19 + 2.2, -17, 104, M["wood"], .8, col=True)
    cube(-19, -21, 94, 19, -17, 104, M["wood"], 1.5); cube(-19, -21, 54, 19, -17, 58, M["wood"], .8)
    cushion(-15, -20.5, 60, 15, -16.5, 92, M["velvet"], .3)
def desk():
    W, D = 150, 72
    cube(-W / 2, -D / 2, 74, W / 2, D / 2, 78, M["wood2"], 1.2, col=True); cube(-W / 2 + 6, -D / 2 + 6, 78, W / 2 - 6, D / 2 - 6, 78.3, M["leather"], 0)
    for sx in (-1, 1):                                                       # pedestals of drawers, kneehole between
        a, b = (-W / 2 + 2, -W / 2 + 48) if sx < 0 else (W / 2 - 48, W / 2 - 2)
        cube(a, -D / 2 + 2, 6, b, D / 2 - 2, 74, M["wood2"], .8, col=True); cube(a - 1, -D / 2 + 1, 0, b + 1, D / 2 - 1, 7, M["wood2"], .8)
        for k in range(3): z = 10 + k * 21; cube(a + 3, D / 2 - 2, z, b - 3, D / 2 - .5, z + 18, M["wood2"], .5); knob((a + b) / 2, D / 2, z + 9)
    cube(-W / 2 + 48, -D / 2 + 2, 62, W / 2 - 48, D / 2 - 2, 74, M["wood2"], .5); knob(0, D / 2 - 1, 68)
    lathe(-50, -18, [(0, 78), (8, 78), (6, 80), (1.2, 82), (1.2, 112), (0, 112)], M["brass"]); lathe(-50, -18, [(0, 104), (11, 104), (5, 116), (0, 116)], M["glass"])
    for k in range(4): cube(-5 + k * 3, -8 + k * 2, 78.3 + k * .15, 21 + k * 3, 12 + k * 2, 78.4 + k * .15, M["paper"], 0)
    lathe(40, -10, [(0, 78), (3.5, 78), (3.5, 86), (0, 86)], M["glass"])
def clock():
    cube(-30, -18, 0, 30, 18, 46, M["wood"], 1.5, col=True); cube(-33, -20, 0, 33, 20, 8, M["wood"], 1)
    cube(-24, -14, 46, 24, 14, 160, M["wood"], 1.2, col=True); cube(-16, 14, 60, 16, 15, 150, M["glass"], .3)
    cyl(0, 15.5, 132, 0, 15.5, 76, .5, M["brass"], 6); cyl(0, 16, 76, 0, 17, 76, 8, M["brass"], 24)  # pendulum
    cube(-30, -18, 160, 30, 18, 222, M["wood"], 1.5, col=True); moulding(-30, 30, -18, 18, 222, 10, M["wood"])
    cyl(0, 18, 192, 0, 19.5, 192, 19, M["brass"], 32); cyl(0, 19.5, 192, 0, 20, 192, 17, M["paper"], 32)
    cube(-.6, 20, 192, .6, 20.5, 206, M["iron"], 0); cube(0, 20, 191.4, 11, 20.5, 192.6, M["iron"], 0)
    for x in (-24, 0, 24): lathe(x, 0, [(0, 232), (3, 232), (1.5, 236), (2.5, 240), (0, 246)], M["brass"])

MODELS = {"bed": bed, "nightstand": nightstand, "wardrobe": wardrobe, "sofa": sofa, "armchair": armchair, "coffee": coffee, "fireplace": fireplace,
          "bookshelf": bookshelf, "dining": dining, "chair": chair, "desk": desk, "clock": clock}

def build(name):
    bpy.ops.wm.read_factory_settings(use_empty=True); PARTS.clear(); COLL.clear(); M.clear(); mats(); MODELS[name]()
    bpy.ops.object.select_all(action="DESELECT")
    for o in PARTS: o.select_set(True)
    bpy.context.view_layer.objects.active = PARTS[0]
    for o in PARTS:
        bpy.context.view_layer.objects.active = o
        for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.context.view_layer.objects.active = PARTS[0]; bpy.ops.object.join(); o = bpy.context.active_object; o.name = o.data.name = "SM_F_" + name
    for p in o.data.polygons: p.use_smooth = True
    bm = bmesh.new(); bm.from_mesh(o.data); uv = bm.loops.layers.uv.verify()       # box UVs in world cm, scaled per material
    for f in bm.faces:
        r = REP.get(o.data.materials[f.material_index].name, 100) * S; n = f.normal; ax = max(range(3), key=lambda i: abs(n[i]))
        for l in f.loops:
            c = l.vert.co; l[uv].uv = ((c.x, c.y) if ax == 2 else (c.y, c.z) if ax == 0 else (c.x, c.z)); l[uv].uv = (l[uv].uv[0] / r, l[uv].uv[1] / r)
    bm.to_mesh(o.data); bm.free()
    return o

def preview(names):
    """One studio render per model, 3/4 front view, into a contact sheet."""
    tiles = []
    for n in names:
        o = build(n); sc = bpy.context.scene
        sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = sc.render.resolution_y = 512; sc.render.film_transparent = False
        w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.06, .06, .07, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .6
        bpy.ops.mesh.primitive_plane_add(size=20); fl = bpy.context.active_object; fl.data.materials.append(mat("floor", (.12, .09, .07), .6, kind="wood", scale=1.5))
        dims = o.dimensions; r = max(dims) * 1.55 + .6; c = Vector((0, 0, dims.z * .45))
        cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 45
        cam.location = c + Vector((r * .62, r * .78, r * .42)); cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler()
        for loc, e, sz in (((3, 4, 5), 900, 3), ((-4, 2, 3), 300, 4), ((0, -4, 4), 400, 3)):
            L = bpy.data.objects.new("L", bpy.data.lights.new("L", "AREA")); L.data.energy = e; L.data.size = sz; sc.collection.objects.link(L)
            L.location = loc; L.rotation_euler = (Vector((0, 0, .8)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        p = os.path.join(OUT, f"pv_{n}.png"); sc.render.filepath = p; bpy.ops.render.render(write_still=True); tiles.append(p)
        print("PREVIEW", n, len(o.data.polygons), "faces", flush=True)
    imgs = [bpy.data.images.load(p) for p in tiles]; cols = 4; rows = math.ceil(len(imgs) / cols)
    sheet = bpy.data.images.new("sheet", 512 * cols, 512 * rows); px = [0.0] * (512 * cols * 512 * rows * 4)
    for k, im in enumerate(imgs):
        src = list(im.pixels); cx, cy = (k % cols) * 512, (rows - 1 - k // cols) * 512
        for yy in range(512):
            a = ((cy + yy) * 512 * cols + cx) * 4; px[a:a + 512 * 4] = src[yy * 512 * 4:(yy + 1) * 512 * 4]
    sheet.pixels = px; sheet.filepath_raw = os.path.join(OUT, "preview.png"); sheet.file_format = "PNG"; sheet.save()

names = ONLY or list(MODELS)
if PREVIEW: preview(names)
else:
    for n in names:
        o = build(n); cols = []
        for k, (x0, y0, z0, x1, y1, z1) in enumerate(COLL or [tuple(v / S for v in (*o.bound_box[0], *o.bound_box[6]))]):   # UCX_ boxes: player collision in UEFN
            me = bpy.data.meshes.new(f"UCX_{o.name}_{k:02d}"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
            for v in bm.verts: v.co = Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0 + z1) / 2 + v.co.z * (z1 - z0))) * S
            bm.to_mesh(me); bm.free(); c = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(c); cols.append(c)
        bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); [c.select_set(True) for c in cols]; bpy.context.view_layer.objects.active = o
        bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, o.name + ".fbx"), use_selection=True, apply_unit_scale=True, apply_scale_options="FBX_SCALE_UNITS", axis_forward="X", axis_up="Z",
                                 bake_space_transform=True, object_types={"MESH"}, mesh_smooth_type="FACE", add_leaf_bones=False, path_mode="COPY", embed_textures=True)
        print("BUILT", n, len(o.data.polygons), "faces", "collision", len(cols), flush=True)
