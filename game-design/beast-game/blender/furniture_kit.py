"""Beast Train furniture, built in Blender (zaiyh 2026-12-17: "start making the models in blender, I'm not impressed" with the
Fortnite library pieces). Victorian mansion set first. Every model: origin bottom centre, front faces +Y, sizes in cm,
bevelled edges, turned legs (lathe), soft cushions (subdivided), its own collision boxes (UCX_).
blender -b -P furniture_kit.py -- <out dir> [preview] [names...]
  preview: renders a contact sheet <out>/preview.png instead of exporting FBX"""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix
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
             stained=tmat("M_F_Stained", "stained", 60), red2=tmat("M_F_PaintRed", "paintred", 120), blue2=tmat("M_F_PaintBlue", "paintblue", 120),
             green2=tmat("M_F_PaintGreen", "paintgreen", 120), cream2=tmat("M_F_PaintCream", "paintcream", 120), yellow2=tmat("M_F_PaintYellow", "paintyellow", 120),
             tin=tmat("M_F_Tin", "tin", 100), rubber=tmat("M_F_Rubber", "rubber", 40), screen=mat("M_F_Screen", (.05, .5, .2), .2),
             brass=mat("M_F_Brass", (.75, .52, .2), .3, 1), iron=mat("M_F_Iron", (.05, .05, .05), .5, 1), black=mat("M_F_Soot", (.02, .02, .02), .9),
             leaf=mat("M_F_Leaf", (.04, .09, .03), .6, kind="fabric"), soil=mat("M_F_Soil", (.06, .04, .025), .95, kind="stone"),
             red=mat("M_F_Red", (.35, .03, .03), .4), ivory=mat("M_F_Ivory", (.75, .72, .62), .3),
             glass=mat("M_F_Glass", (.05, .07, .08), .05, .2), paper=mat("M_F_Paper", (.85, .8, .68), .8), ember=mat("M_F_Ember", (1, .25, .03), .5),
             **{f"book{i}": mat(f"M_F_Book{i}", c, .7, kind="fabric") for i, c in enumerate([(.25, .03, .03), (.03, .1, .05), (.05, .06, .2), (.3, .2, .08), (.12, .08, .06), (.4, .32, .2)])})
    M["ember"].node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1, .3, .05, 1)
    M["ember"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6
    M["screen"].node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (.1, .9, .35, 1)
    M["screen"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 3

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

# ---------------------------------------------------------------- hospital (long pieces: head at -Y, foot at +Y = front)
def caster(x, y, m=None):
    cyl(x - 1.5, y, 5, x + 1.5, y, 5, 5, M["iron"], 14); cyl(x, y, 5, x, y, 14, 1.2, m or M["steel"], 8)
def tube_rect(x0, y0, x1, y1, z, r, m):
    cyl(x0, y0, z, x1, y0, z, r, m, 10); cyl(x0, y1, z, x1, y1, z, r, m, 10); cyl(x0, y0, z, x0, y1, z, r, m, 10); cyl(x1, y0, z, x1, y1, z, r, m, 10)
def hbed():
    W, Lg = 100, 215
    cube(-W / 2, -Lg / 2, 38, W / 2, Lg / 2, 46, M["steel"], 1, col=True)
    for sx in (-1, 1):
        for sy in (-1, 1): cube(sx * (W / 2 - 6) - 2.5, sy * (Lg / 2 - 8) - 2.5, 14, sx * (W / 2 - 6) + 2.5, sy * (Lg / 2 - 8) + 2.5, 38, M["steel"], .6); caster(sx * (W / 2 - 6), sy * (Lg / 2 - 8))
    cube(-W / 2 + 2, -Lg / 2 - 4, 30, W / 2 - 2, -Lg / 2 + 2, 110, M["enamel"], 3, col=True)                     # headboard
    cube(-W / 2 + 2, Lg / 2 - 2, 30, W / 2 - 2, Lg / 2 + 4, 88, M["enamel"], 3, col=True); cube(-20, Lg / 2 + 4, 70, 20, Lg / 2 + 5, 80, M["paper"], .3)  # footboard + chart
    for sx in (-1, 1):                                                                                          # side rails
        x = sx * (W / 2 + 1); cyl(x, -Lg / 2 + 20, 80, x, Lg / 2 - 70, 80, 1.6, M["steel"], 10); cyl(x, -Lg / 2 + 20, 62, x, Lg / 2 - 70, 62, 1.6, M["steel"], 10)
        for y in (-Lg / 2 + 20, -10, Lg / 2 - 70): cyl(x, y, 46, x, y, 80, 1.6, M["steel"], 10)
    cushion(-W / 2 + 4, -Lg / 2 + 4, 46, W / 2 - 4, Lg / 2 - 4, 60, M["vinyl"], .3)
    cushion(-W / 2 + 6, -Lg / 2 + 60, 58, W / 2 - 6, Lg / 2 - 6, 64, M["linen"], .3, sag=1)                      # sheet
    cushion(-30, -Lg / 2 + 8, 60, 30, -Lg / 2 + 40, 74, M["linen"], .5)
def iv():
    for a in range(5):
        r = math.radians(a * 72); cyl(0, 0, 10, math.cos(r) * 30, math.sin(r) * 30, 8, 1.5, M["steel"], 8); caster(math.cos(r) * 30, math.sin(r) * 30)
    cyl(0, 0, 8, 0, 0, 200, 1.4, M["steel"], 10); cyl(-18, 0, 196, 18, 0, 196, .9, M["steel"], 8)
    cushion(8, -3, 160, 22, 3, 188, M["glass"], .3); cyl(15, 0, 160, 15, 0, 120, .4, M["glass"], 6)
    cushion(-22, -3, 166, -10, 3, 186, M["ember"], .3)                                                          # a red bag
def monitor():
    for a in range(5):
        r = math.radians(a * 72 + 36); cyl(0, 0, 10, math.cos(r) * 28, math.sin(r) * 28, 8, 1.5, M["steel"], 8); caster(math.cos(r) * 28, math.sin(r) * 28)
    cyl(0, 0, 8, 0, 0, 110, 2.5, M["steel"], 12); cube(-10, -8, 98, 10, 8, 102, M["steel"], .5)
    cube(-24, -10, 102, 24, 10, 140, M["enamel"], 2, col=True); cube(-19, 10, 108, 13, 11, 135, M["black"], .3); cube(-17, 11, 110, 11, 11.5, 133, M["screen"], 0)
    for k in range(3): cube(15, 10, 112 + k * 8, 20, 11.5, 117 + k * 8, M["iron"], .5)
def curtain():
    cyl(0, -125, 212, 0, 125, 212, 1.5, M["steel"], 10)
    for y in (-125, 125): cyl(0, y, 212, 0, y, 240, 1.2, M["steel"], 8)
    n = 28
    for k in range(n):                                                         # pleats: alternating panels
        y0 = -120 + k * 240 / n; cube((-3 if k % 2 else 1), y0, 20, (-1 if k % 2 else 3), y0 + 240 / n + .4, 208, M["vinyl"], 0)
    COLL.append((-4, -122, 20, 4, 122, 208))
def gurney():
    W, Lg = 66, 200
    tube_rect(-W / 2, -Lg / 2, W / 2, Lg / 2, 62, 1.8, M["steel"]); tube_rect(-W / 2 + 4, -Lg / 2 + 10, W / 2 - 4, Lg / 2 - 10, 22, 1.8, M["steel"])
    for sx in (-1, 1):
        for sy in (-1, 1): cyl(sx * (W / 2 - 4), sy * (Lg / 2 - 10), 14, sx * (W / 2 - 2), sy * (Lg / 2 - 2), 62, 1.8, M["steel"], 8); caster(sx * (W / 2 - 4), sy * (Lg / 2 - 10))
    cushion(-W / 2 + 2, -Lg / 2 + 2, 62, W / 2 - 2, Lg / 2 - 2, 72, M["vinyl"], .3); COLL.append((-W / 2, -Lg / 2, 0, W / 2, Lg / 2, 72))
    for sy in (-1, 1): cyl(-W / 2 + 6, sy * (Lg / 2 + 6), 80, W / 2 - 6, sy * (Lg / 2 + 6), 80, 1.6, M["steel"], 8); [cyl(sx * (W / 2 - 6), sy * (Lg / 2 + 6), 62, sx * (W / 2 - 6), sy * (Lg / 2 + 6), 80, 1.6, M["steel"], 8) for sx in (-1, 1)]
    for k in range(3): cyl(-W / 2 + 4, -40 + k * 40, 72, W / 2 - 4, -40 + k * 40, 72, 2.4, M["leather"], 8)   # straps
def optable():
    cube(-30, -45, 0, 30, 45, 8, M["steel"], 2, col=True); cyl(0, 0, 8, 0, 0, 80, 10, M["enamel"], 20)
    cube(-26, -95, 80, 26, 95, 86, M["steel"], 1, col=True)
    for y in (-95, -30, 30): cushion(-28, y + 1, 86, 28, y + 64, 96, M["black"], .25)
    cushion(-14, -108, 86, 14, -95, 94, M["black"], .3)
    for sx in (-1, 1): cube(sx * 28, -20, 84, sx * 70, -6, 88, M["steel"], .8); cushion(sx * 30 if sx > 0 else -70, -21, 88, 70 if sx > 0 else -30, -5, 92, M["black"], .4)
    cyl(80, 20, 0, 80, 20, 95, 1.4, M["steel"], 8); cube(60, 5, 95, 100, 35, 97, M["steel"], .8)            # instrument tray
    for k in range(4): cube(66 + k * 7, 12, 97, 68 + k * 7, 28, 97.6, M["brass"], .2)
def bench():
    W = 200; cube(-W / 2, -4, 30, W / 2, 4, 36, M["steel"], .8)
    for x in (-W / 2 + 15, W / 2 - 15): cube(x - 3, -25, 0, x + 3, 25, 4, M["steel"], .8); cube(x - 3, -3, 4, x + 3, 3, 32, M["steel"], .8)
    for k in (-1, 0, 1):
        x = k * 64; cushion(x - 28, -24, 38, x + 28, 22, 46, M["vinyl"], .3); cube(x - 28, -27, 42, x + 28, -22, 82, M["steel"], .8)
        cushion(x - 26, -24, 52, x + 26, -19, 82, M["vinyl"], .3); cube(x + 30, -20, 36, x + 33, 20, 62, M["steel"], .5); cube(x + 29, -20, 62, x + 34, 22, 65, M["walnut"] if "walnut" in M else M["wood2"], .5)
    COLL.append((-W / 2, -27, 0, W / 2, 24, 82))
def reception():
    W = 300; cube(-W / 2, -35, 0, W / 2, 35, 76, M["enamel"], 1.5, col=True); cube(-W / 2 - 2, -37, 76, W / 2 + 2, 37, 80, M["wood2"], 1)
    cube(-W / 2, 30, 80, W / 2, 42, 110, M["enamel"], 1.5, col=True); cube(-W / 2 - 2, 26, 110, W / 2 + 2, 46, 114, M["wood2"], 1)
    for k in range(5): cube(-W / 2 + 10 + k * 58, 35, 8, -W / 2 + 60 + k * 58, 36, 70, M["enamel"], .6)
    cube(-60, -15, 80, -20, -5, 112, M["enamel"], 1); cube(-58, -5, 84, -22, -4.5, 108, M["screen"], 0)        # old monitor
    for k in range(5): cube(20 + k * 3, -10 + k * 2, 80 + k * .2, 50 + k * 3, 12 + k * 2, 80.2 + k * .2, M["paper"], 0)
    lathe(-100, 0, [(0, 80), (5, 80), (5, 88), (0, 88)], M["steel"])
def filecab():
    cube(-24, -32, 0, 24, 32, 132, M["steel"], .8, col=True)
    for k in range(4):
        z = 6 + k * 31; o = 14 if k == 1 else 0                              # one drawer pulled out
        cube(-22, 32, z, 22, 33.5 + o, z + 28, M["steel"], .6); cube(-8, 33.5 + o, z + 18, 8, 36 + o, z + 21, M["brass"], .3); cube(-5, 33.5 + o, z + 22, 5, 34 + o, z + 25, M["paper"], 0)
        if o: [cube(-20, 33.5 + q * 3, z + 22, 20, 34.5 + q * 3, z + 34, M["paper"], 0) for q in range(4)]
def odesk():
    W, D = 150, 75
    cube(-W / 2, -D / 2, 72, W / 2, D / 2, 76, M["wood2"], 1, col=True); cube(W / 2 - 42, -D / 2 + 2, 0, W / 2 - 2, D / 2 - 2, 72, M["steel"], .8, col=True)
    for k in range(3): z = 4 + k * 22; cube(W / 2 - 40, D / 2 - 2, z, W / 2 - 4, D / 2 - .5, z + 20, M["steel"], .5); cube(W / 2 - 28, D / 2 - .5, z + 13, W / 2 - 16, D / 2 + 1.5, z + 15, M["brass"], .3)
    cube(-W / 2 + 2, -D / 2 + 2, 0, -W / 2 + 6, D / 2 - 2, 72, M["steel"], .5); cube(-W / 2 + 2, -D / 2 + 2, 0, W / 2 - 42, -D / 2 + 4, 60, M["steel"], .5)
    cube(-35, -30, 76, 5, 5, 112, M["enamel"], 3); cube(-31, 5, 82, 1, 6, 106, M["black"], .5)                # CRT
    for k in range(6): cube(15 + k * 2, -12 + k * 3, 76 + k * .2, 41 + k * 2, 14 + k * 3, 76.2 + k * .2, M["paper"], 0)
def ochair():
    for a in range(5):
        r = math.radians(a * 72); cyl(0, 0, 9, math.cos(r) * 30, math.sin(r) * 30, 7, 1.8, M["iron"], 8); caster(math.cos(r) * 30, math.sin(r) * 30, M["iron"])
    cyl(0, 0, 8, 0, 0, 42, 2.5, M["steel"], 12); cushion(-24, -22, 42, 24, 24, 52, M["leather"], .3)
    cube(-3, -24, 46, 3, -20, 70, M["iron"], .5); cushion(-22, -28, 62, 22, -20, 100, M["leather"], .3); COLL.append((-30, -30, 0, 30, 30, 100))
def shelves():
    W, D, H = 120, 45, 200
    for sx in (-1, 1):
        for sy in (-1, 1): cube(sx * W / 2 - 2, sy * D / 2 - 2, 0, sx * W / 2 + 2, sy * D / 2 + 2, H, M["steel"], .4)
    R = random.Random(9)
    for k in range(5):
        z = 8 + k * 46; cube(-W / 2, -D / 2, z, W / 2, D / 2, z + 2, M["steel"], .4)
        x = -W / 2 + 4
        while x < W / 2 - 20 and k < 4:
            if R.random() < .5: w = R.uniform(20, 34); cube(x, -D / 2 + 4, z + 2, x + w, D / 2 - 4, z + 2 + R.uniform(16, 30), M["paper"], 1); x += w + 3
            else:
                for q in range(R.randint(2, 4)): lathe(x + 5 + q * 9, R.uniform(-8, 8), [(0, z + 2), (4, z + 2), (4, z + 16), (1.5, z + 20), (1.5, z + 23), (0, z + 23)], R.choice([M["glass"], M["enamel"], M["vinyl"]]), 10)
                x += 40
    COLL.append((-W / 2, -D / 2, 0, W / 2, D / 2, H))
def wheelchair():
    for sx in (-1, 1):
        x = sx * 30
        lathe(0, 0, [(0, -1.5), (29, -1.5), (30, 0), (29, 1.5), (0, 1.5)], M["iron"], 32, rot=(0, math.pi / 2, 0)).location = (x * S, -8 * S, 30 * S)
        lathe(0, 0, [(26, -1), (27.5, 0), (26, 1)], M["steel"], 32, rot=(0, math.pi / 2, 0)).location = ((x + sx * 2.5) * S, -8 * S, 30 * S)
        cyl(x - 1, 26, 7, x + 1, 26, 7, 7, M["iron"], 12)                # front caster
        cyl(x * .8, 26, 14, x * .8, 26, 50, 1.3, M["steel"], 8); cyl(x * .8, -10, 50, x * .8, 26, 50, 1.3, M["steel"], 8)
        cyl(x * .8, -12, 50, x * .8, -16, 96, 1.3, M["steel"], 8); cyl(x * .8, -16, 96, x * .8, -24, 96, 1.6, M["black"], 8)
        cyl(x * .8, -10, 66, x * .8, 18, 66, 1.3, M["steel"], 8); cube(x * .8 - 3, -6, 66, x * .8 + 3, 16, 70, M["leather"], 1)
        cyl(x * .5, 26, 14, x * .4, 40, 10, 1.2, M["steel"], 8); cube(x * .4 - 8, 36, 9, x * .4 + 8, 44, 11, M["iron"], .5)
    cushion(-24, -10, 46, 24, 26, 52, M["leather"], .2); cube(-24, -14, 52, 24, -11, 92, M["leather"], .8)
    COLL.append((-33, -20, 0, 33, 44, 96))
# ---------------------------------------------------------------- ward
def cot(z0=0, m=None, posts=True):
    W, Lg = 90, 200; m = m or M["rust"]
    for sx in (-1, 1):
        for sy in (-1, 1):
            if posts: cyl(sx * W / 2, sy * Lg / 2, z0, sx * W / 2, sy * Lg / 2, z0 + (100 if sy < 0 else 80), 2.2, m, 10)
        cyl(sx * W / 2, -Lg / 2, z0 + 40, sx * W / 2, Lg / 2, z0 + 40, 2, m, 10)
    for sy, h in ((-1, 100), (1, 80)):
        cyl(-W / 2, sy * Lg / 2, z0 + h - 4, W / 2, sy * Lg / 2, z0 + h - 4, 1.8, m, 10); cyl(-W / 2, sy * Lg / 2, z0 + 40, W / 2, sy * Lg / 2, z0 + 40, 1.8, m, 10)
        for k in range(1, 6): x = -W / 2 + k * W / 6; cyl(x, sy * Lg / 2, z0 + 40, x, sy * Lg / 2, z0 + h - 4, 1, m, 8)
    for k in range(9): cyl(-W / 2, -Lg / 2 + 10 + k * 22.5, z0 + 40, W / 2, -Lg / 2 + 10 + k * 22.5, z0 + 40, .6, m, 6)   # springs
    cushion(-W / 2 + 3, -Lg / 2 + 3, z0 + 41, W / 2 - 3, Lg / 2 - 3, z0 + 52, M["stained"], .3, sag=2)
    COLL.append((-W / 2 - 2, -Lg / 2 - 2, z0, W / 2 + 2, Lg / 2 + 2, z0 + 52))
def pbed():
    cot(); cushion(-28, -96, 52, 28, -70, 62, M["stained"], .5)
    for y in (-40, 20, 70):                                                    # restraint straps hanging over the sides
        cube(-47, y - 4, 50, 47, y + 4, 53, M["leather"], .5)
        for sx in (-1, 1): cube(sx * 46 - .6, y - 4, 22, sx * 46 + .6, y + 4, 52, M["leather"], .3); cube(sx * 46 - 1.2, y - 3, 30, sx * 46 + 1.2, y + 3, 35, M["brass"], .3)
def bunk():
    cot(0, posts=False); cot(140, posts=False)
    for sx in (-1, 1):
        for sy in (-1, 1): cyl(sx * 45, sy * 100, 0, sx * 45, sy * 100, 240, 2.4, M["rust"], 10)
    for k in range(5): cyl(45, 60, 20 + k * 30, 45, 90, 20 + k * 30, 1.4, M["rust"], 8)                        # ladder
    COLL.append((-48, -102, 0, 48, 102, 240))
def restraintchair():
    cube(-32, -30, 0, 32, 30, 46, M["wood"], 1.5, col=True); cube(-32, -34, 46, 32, -26, 150, M["wood"], 1.5, col=True)
    cube(-10, -36, 150, 10, -26, 176, M["wood"], 1.5)                                                         # head block
    for sx in (-1, 1):
        cube(sx * 32 - 5 * sx, -30, 46, sx * 32 + (1 if sx > 0 else -1) * 3, 30, 72, M["wood"], 1.2); cube(sx * 34 - 6, -30, 72, sx * 34 + 6, 32, 78, M["wood"], 1.2)
        cube(sx * 34 - 7, 0, 70, sx * 34 + 7, 8, 80, M["leather"], .5); cube(sx * 34 - 2, 2, 80, sx * 34 + 2, 6, 81, M["brass"], .3)   # wrist straps
        cube(sx * 16 - 9, 26, 10, sx * 16 + 9, 33, 18, M["leather"], .5)                                      # ankle straps
    cube(-34, -27, 100, 34, -20, 108, M["leather"], .5); cube(-12, -27, 158, 12, -21, 164, M["leather"], .5)
    cushion(-28, -26, 46, 28, 26, 52, M["stained"], .3)
def toilet():
    cube(-22, -30, 0, 22, -10, 72, M["steel"], 1.5, col=True)
    lathe(0, 8, [(0, 0), (14, 0), (15, 20), (19, 38), (20, 42), (14, 42), (13, 36), (0, 30)], M["steel"], 24)
    COLL.append((-20, -12, 0, 20, 28, 42)); cube(-6, -12, 58, 6, -9, 64, M["iron"], .5)
def sink():
    cube(-25, -22, 0, 25, -18, 40, M["steel"], .8, col=True)
    lathe(0, 2, [(0, 22), (16, 22), (20, 34), (21, 38), (17, 38), (14, 26), (0, 26)], M["steel"], 24); cube(-16, -18, 22, 16, -12, 38, M["steel"], .8)
    cyl(0, -16, 40, 0, -4, 46, 1.2, M["steel"], 8); cyl(0, -16, 0, 0, -16, 22, 2, M["iron"], 8)
def foldtable():
    W, D = 180, 75; cube(-W / 2, -D / 2, 70, W / 2, D / 2, 74, M["enamel"], 1, col=True)
    for sx in (-1, 1):
        x = sx * (W / 2 - 20); cyl(x, -D / 2 + 6, 0, x, D / 2 - 6, 70, 1.6, M["steel"], 8); cyl(x, D / 2 - 6, 0, x, -D / 2 + 6, 70, 1.6, M["steel"], 8)
        cyl(x, -D / 2 + 8, 70, x, D / 2 - 8, 70, 1.4, M["steel"], 8)
    for k in range(3): cube(-60 + k * 45, -10, 74, -40 + k * 45, 10, 76, M["steel"], .5)                        # trays
def mattress():
    cushion(-45, -95, 0, 45, 95, 14, M["stained"], .4, sag=3); cushion(-30, -92, 12, 30, -68, 20, M["stained"], .5)

# ---------------------------------------------------------------- the rest (replace the last Fortnite library pieces)
def dresser():
    W, D, H = 120, 50, 84
    cube(-W / 2, -D / 2, 10, W / 2, D / 2, H, M["wood"], 1, col=True); cube(-W / 2 - 3, -D / 2 - 3, H, W / 2 + 3, D / 2 + 3, H + 4, M["wood2"], 1)
    for x in (-W / 2 + 6, W / 2 - 6): leg(x, D / 2 - 6, 10, 4, M["wood"], "bun"); leg(x, -D / 2 + 6, 10, 4, M["wood"], "bun")
    for k in range(4):
        z = 14 + k * 17
        if k == 3: [cube(sx * 2 + (-W / 2 + 4 if sx < 0 else 0), D / 2, z, (0 if sx < 0 else W / 2 - 4) - sx * 2, D / 2 + 1.5, z + 15, M["wood"], .6) for sx in (-1, 1)]
        else: cube(-W / 2 + 4, D / 2, z, W / 2 - 4, D / 2 + 1.5, z + 15, M["wood"], .6)
        for x in ((-30, 30) if k < 3 else (-30, 30)): knob(x, D / 2 + 1.5, z + 7.5)
    cube(-40, -D / 2 + 2, H + 4, 40, -D / 2 + 6, H + 90, M["wood2"], 1); cube(-35, -D / 2 + 6, H + 9, 35, -D / 2 + 6.5, H + 85, M["glass"], 0)   # mirror
    lathe(30, 5, [(0, H + 4), (5, H + 4), (4, H + 8), (1, H + 14), (1, H + 22), (0, H + 22)], M["brass"], 14)
def trunk():
    W, D, H = 100, 55, 52
    cube(-W / 2, -D / 2, 0, W / 2, D / 2, H - 14, M["leather"], 1, col=True)
    lathe(0, 0, [(0, -W / 2), (D / 2, -W / 2), (D / 2, W / 2), (0, W / 2)], M["leather"], 24, rot=(0, math.pi / 2, 0)).location = (0, 0, (H - 14) * S)
    COLL.append((-W / 2, -D / 2, H - 14, W / 2, D / 2, H))
    for x in (-W / 2 + 15, -12, 12, W / 2 - 15): cube(x - 2.5, -D / 2 - .8, 0, x + 2.5, D / 2 + .8, H - 14, M["wood2"], .4)   # slats
    for sx in (-1, 1):
        for sy in (-1, 1): cube(sx * W / 2 - (6 if sx > 0 else -1) - 0, sy * D / 2 - (6 if sy > 0 else -1), 0, sx * W / 2 + (1 if sx > 0 else 6) - 0, sy * D / 2 + (1 if sy > 0 else 6), 8, M["brass"], .4)
    cube(-6, D / 2, H - 22, 6, D / 2 + 2, H - 10, M["brass"], .5); cube(-W / 2 - 3, -6, 25, -W / 2, 6, 29, M["leather"], .5); cube(W / 2, -6, 25, W / 2 + 3, 6, 29, M["leather"], .5)
def covered():
    """Furniture under a dust sheet: a sofa shape with the sheet hanging to the floor."""
    W, D = 210, 90
    cushion(-W / 2, -D / 2, 0, W / 2, D / 2, 48, M["linen"], .6, sag=2); cushion(-W / 2, -D / 2, 40, W / 2, -D / 2 + 30, 95, M["linen"], .7)
    for sx in (-1, 1): cushion(sx * W / 2 - (24 if sx > 0 else 0), -D / 2, 40, sx * W / 2 + (0 if sx > 0 else 24), D / 2, 70, M["linen"], .8)
    for k in range(9): x = -W / 2 + 12 + k * (W - 24) / 8; cushion(x - 7, D / 2 - 2, 0, x + 7, D / 2 + 4, 46, M["linen"], .9)   # folds
    COLL.append((-W / 2, -D / 2, 0, W / 2, D / 2 + 4, 95))
def sideboard():
    W, D, H = 200, 50, 90
    cube(-W / 2, -D / 2, 14, W / 2, D / 2, H, M["wood2"], 1, col=True); cube(-W / 2 - 4, -D / 2 - 4, H, W / 2 + 4, D / 2 + 4, H + 4, M["wood2"], 1)
    for x in (-W / 2 + 6, W / 2 - 6):
        for y in (-D / 2 + 6, D / 2 - 6): leg(x, y, 14, 3.5, M["wood2"], "turned")
    for k in range(3):
        a = -W / 2 + 4 + k * (W - 8) / 3; b = a + (W - 8) / 3 - 2
        cube(a, D / 2, 66, b, D / 2 + 1.5, 84, M["wood2"], .6); knob((a + b) / 2, D / 2 + 1.5, 75)
        panel(a, b, 18, 62, D / 2, M["wood2"], 5, 1.4); knob(b - 8, D / 2 + 3, 40)
    cube(-W / 2 + 10, -D / 2 + 2, H + 4, W / 2 - 10, -D / 2 + 5, H + 30, M["wood2"], 1)
    for x in (-60, 60): lathe(x, 0, [(0, H + 4), (6, H + 4), (5, H + 7), (2, H + 10), (2, H + 26), (5, H + 30), (0, H + 30)], M["brass"], 14)
    for k in range(3): lathe(-10 + k * 14, 5, [(0, H + 4), (8, H + 4), (8, H + 5), (0, H + 5)], M["ivory"], 18)          # plates
def piano():
    """Upright piano: case, keyboard shelf, keys, music stand, stool in front."""
    W, D, H = 150, 62, 130
    cube(-W / 2, -D / 2, 0, W / 2, D / 2 - 20, H, M["wood2"], 1, col=True); cube(-W / 2 - 2, -D / 2 - 2, H, W / 2 + 2, D / 2 - 18, H + 4, M["wood2"], 1)
    for sx in (-1, 1): cube(sx * W / 2 - (6 if sx > 0 else 0), D / 2 - 20, 0, sx * W / 2 + (0 if sx > 0 else 6), D / 2, 76, M["wood2"], 1)
    cube(-W / 2 + 6, D / 2 - 20, 66, W / 2 - 6, D / 2 - 2, 72, M["wood2"], .8); COLL.append((-W / 2, D / 2 - 20, 0, W / 2, D / 2, 76))
    cube(-W / 2 + 7, D / 2 - 18, 72, W / 2 - 7, D / 2 - 3, 74, M["ivory"], .2)
    for k in range(36):
        if k % 7 not in (2, 6): x = -W / 2 + 12 + k * (W - 24) / 36; cube(x, D / 2 - 18, 74, x + 1.6, D / 2 - 8, 75.5, M["black"], .2)
    panel(-W / 2 + 10, W / 2 - 10, 80, H - 8, D / 2 - 20, M["wood2"], 5, 1.4); cube(-30, D / 2 - 22, 84, 30, D / 2 - 19, 104, M["paper"], 0)
    for x in (-40, 40): lathe(x, D / 2 - 26, [(0, H + 4), (4, H + 4), (3, H + 12), (1, H + 14), (1, H + 26), (0, H + 26)], M["brass"], 12)
    cube(-25, D / 2 + 25, 44, 25, D / 2 + 55, 50, M["velvet"], 1.5); [leg(x, y, 44, 2.6, M["wood2"]) for x in (-21, 21) for y in (D / 2 + 29, D / 2 + 51)]
def rug():
    W, D = 300, 200
    cube(-W / 2, -D / 2, 0, W / 2, D / 2, .8, M["book0"], .2); cube(-W / 2 + 18, -D / 2 + 18, .8, W / 2 - 18, D / 2 - 18, 1.2, M["velvet"], .2)
    cube(-W / 2 + 30, -D / 2 + 30, 1.2, W / 2 - 30, D / 2 - 30, 1.4, M["book4"], .2); cube(-50, -35, 1.4, 50, 35, 1.6, M["velvet"], .2)
    for sx in (-1, 1):
        for k in range(20): y = -D / 2 + 5 + k * (D - 10) / 19; cube(sx * W / 2 - (0 if sx > 0 else 8), y - .6, 0, sx * W / 2 + (8 if sx > 0 else 0), y + .6, .5, M["linen"], 0)   # fringe
def lobbychair():
    cushion(-28, -26, 40, 28, 24, 50, M["vinyl"], .3); cushion(-26, -30, 50, 26, -22, 90, M["vinyl"], .3)
    for sx in (-1, 1):
        cyl(sx * 28, -24, 0, sx * 28, 22, 0, 1.6, M["steel"], 8); cyl(sx * 28, -24, 0, sx * 28, -26, 88, 1.6, M["steel"], 8); cyl(sx * 28, 22, 0, sx * 28, 22, 62, 1.6, M["steel"], 8)
        cyl(sx * 28, -26, 62, sx * 28, 22, 62, 1.6, M["steel"], 8); cube(sx * 28 - 3, -20, 62, sx * 28 + 3, 22, 66, M["wood2"], .8)
    COLL.append((-31, -30, 0, 31, 26, 90))
def vending():
    W, D, H = 100, 80, 190
    cube(-W / 2, -D / 2, 0, W / 2, D / 2, H, M["red"], 2, col=True); cube(-W / 2 + 6, D / 2, 30, W / 2 - 28, D / 2 + 1, H - 10, M["black"], .5)
    for r in range(5):
        for c in range(5):
            z = 42 + r * 26; x = -W / 2 + 12 + c * 12
            lathe(x, D / 2 - 4, [(0, z), (3, z), (3, z + 10), (0, z + 10)], [M["red"], M["leaf"], M["ivory"], M["book2"], M["brass"]][(r + c) % 5], 10)
        cube(-W / 2 + 7, D / 2 - 8, 40 + r * 26, W / 2 - 29, D / 2, 41 + r * 26, M["steel"], .2)
    cube(W / 2 - 24, D / 2, 120, W / 2 - 6, D / 2 + 1.5, 140, M["screen"], .3); [cube(W / 2 - 22 + (q % 3) * 5, D / 2, 90 + (q // 3) * 6, W / 2 - 19 + (q % 3) * 5, D / 2 + 2, 94 + (q // 3) * 6, M["steel"], .3) for q in range(9)]
    cube(-W / 2 + 10, D / 2, 8, W / 2 - 30, D / 2 + 2, 24, M["black"], .8)
def plant():
    lathe(0, 0, [(0, 0), (14, 0), (19, 30), (21, 33), (21, 36), (17, 36), (0, 34)], M["enamel"], 24); cube(-16, -16, 33, 16, 16, 34, M["soil"], 0)
    R = random.Random(4)
    for k in range(16):                                                   # arching leaves on stalks
        a = k * 2.4; L = R.uniform(35, 60); h = R.uniform(30, 75); dx, dy = math.cos(a), math.sin(a)
        cyl(0, 0, 34, dx * L * .5, dy * L * .5, 34 + h, .7, M["leaf"], 6)
        o = cushion(-6, -18, -1, 6, 18, 1, M["leaf"], .9); o.location = (dx * L * .55 * S, dy * L * .55 * S, (34 + h) * S); o.rotation_euler = (R.uniform(-.6, .6), .9, a + math.pi / 2)
    COLL.append((-20, -20, 0, 20, 20, 36))
def cafbench():
    W, D = 240, 170
    cube(-W / 2, -38, 72, W / 2, 38, 76, M["enamel"], 1, col=True)
    for sy in (-1, 1):
        cube(-W / 2 + 10, sy * 70 - 15, 42, W / 2 - 10, sy * 70 + 15, 46, M["vinyl"], 1, col=True)
        for x in (-W / 2 + 30, W / 2 - 30): cube(x - 2, sy * 70 - 2, 0, x + 2, sy * 70 + 2, 42, M["steel"], .5)
    for x in (-W / 2 + 30, W / 2 - 30):
        cube(x - 2, -72, 0, x + 2, 72, 4, M["steel"], .5); cube(x - 2, -2, 0, x + 2, 2, 72, M["steel"], .5); cube(x - 2, -72, 38, x + 2, 72, 42, M["steel"], .5)
    for k in range(3): cube(-70 + k * 50, -20, 76, -40 + k * 50, 0, 78, M["steel"], .5)          # trays


# ---------------------------------------------------------------- junkyard (zaiyh 2026-12-18: "the junkyard map has no design ... horrible textures")
PAINTS = ("red2", "blue2", "green2", "cream2")
def slab(x0, y0, z0, x1, y1, z1, m, R, amt=6, cuts=6):
    """A box beaten out of shape: subdivided, every point pushed in or out, the top caved in more than the sides."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
    cx, cy, cz = (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2
    for v in bm.verts:
        x, y, z = cx + v.co.x * (x1 - x0), cy + v.co.y * (y1 - y0), cz + v.co.z * (z1 - z0)
        k = 1.6 if v.co.z > .4 else 1.0
        v.co = Vector((x + R.uniform(-amt, amt), y + R.uniform(-amt, amt) * k, z + R.uniform(-amt, amt) * .6 * k - (amt * .8 if v.co.z > .4 and abs(v.co.x) < .3 else 0))) * S
    return _obj("s", bm, m)
def tyre(x, y, z, r=36, w=24, axis="Y"):
    """A tyre with a hub hole, standing on edge (axis Y or X) or lying flat (axis Z), centred on x, y, z."""
    p = [(r * .55, -w / 2), (r * .9, -w / 2), (r, -w * .3), (r, w * .3), (r * .9, w / 2), (r * .55, w / 2), (r * .6, 0), (r * .55, -w / 2)]
    o = lathe(0, 0, [(a, b) for a, b in p], M["rubber"], 18)
    o.rotation_euler = {"Y": (math.pi / 2, 0, 0), "X": (0, math.pi / 2, 0), "Z": (0, 0, 0)}[axis]; o.location = (x * S, y * S, z * S); return o
def crushed(x, y, z, L=300, W=150, H=90, seed=1, paint=None):
    """One car flattened into a bale: rusty floor pan, one thick crumpled body in its paint, a squashed roof, a dark band of
    broken glass between them, a wheel and a bumper hanging out. A dark gap under it separates it from the bale below."""
    R = random.Random(seed); m = M[paint or R.choice(PAINTS)]
    slab(x - L / 2 + 6, y - W / 2 + 6, z, x + L / 2 - 6, y + W / 2 - 6, z + H * .14, M["black"], R, 3, 3)          # shadow gap
    slab(x - L / 2 + R.uniform(-6, 6), y - W / 2, z + H * .08, x + L / 2 + R.uniform(-6, 6), y + W / 2, z + H * .25, M["rust"], R, 5)
    dx = R.uniform(-8, 8); slab(x - L / 2 + dx, y - W / 2 - 2, z + H * .22, x + L / 2 + dx, y + W / 2 + 2, z + H * .72, m, R, 6)   # body
    rx = R.uniform(-30, 30); slab(x - L * .36 + rx, y - W / 2 + 8, z + H * .7, x + L * .3 + rx, y + W / 2 - 8, z + H, m, R, 6)   # roof
    for sy in (-1, 1): cube(x - L * .3 + rx, y + sy * (W / 2 - 4) - 3, z + H * .68, x + L * .24 + rx, y + sy * (W / 2 - 4) + 3, z + H * .8, M["glass"], .5)
    for fx in (-.12, .18): cube(x + L * fx - 1, y + W / 2 + 1, z + H * .3, x + L * fx + 1, y + W / 2 + 3.5, z + H * .66, M["black"], 0)  # door seams
    o = tyre(x + R.choice((-1, 1)) * L * .33, y + W / 2 + 2, z + H * .42, 30, 12); o.scale = (1, 1, .6)            # a squashed wheel
    if R.random() < .6: cyl(x - L / 2 + dx, y - W / 2 + 10, z + H * .3, x - L / 2 + dx - 12, y + W / 2 - 10, z + H * .1, 4, M["steel"], 8)
def crushcar(): crushed(0, 0, 0, seed=3); COLL.append((-155, -80, 0, 155, 80, 92))
def carstack():
    R = random.Random(7)
    for k in range(4): crushed(R.uniform(-12, 12), R.uniform(-6, 6), k * 100, 300, 150, 98, seed=20 + k, paint=PAINTS[(k + 1) % 4])
    COLL.append((-165, -85, 0, 165, 85, 400))
def carstack2():
    R = random.Random(9)
    for k in range(3): crushed(R.uniform(-15, 15), R.uniform(-8, 8), k * 100, 300, 150, 98, seed=40 + k, paint=PAINTS[(k + 3) % 4])
    crushed(-40, 0, 300, 220, 140, 80, seed=50, paint="red2")                                             # a smaller one tipped on top
    COLL.append((-165, -85, 0, 165, 85, 380))
def wreck():
    """An old sedan left to rot: no glass on one side, a door gone, sitting low on three flat tyres and a brake drum."""
    m = M["blue2"]; L, W = 440, 176
    cube(-L / 2, -W / 2, 28, L / 2, W / 2, 82, m, 6, 3, col=True)                                       # body
    cube(-L / 2 + 10, -W / 2 + 6, 82, -L / 2 + 120, W / 2 - 6, 92, m, 8, 3)                             # boot lid
    cube(L / 2 - 135, -W / 2 + 6, 82, L / 2 - 10, W / 2 - 6, 96, m, 8, 3)                               # bonnet, sprung up at the front
    cube(-L / 2 + 120, -W / 2 + 12, 82, L / 2 - 135, W / 2 - 12, 88, M["rust"], 2)                       # sill under the cabin
    for x0, x1 in ((-L / 2 + 125, -L / 2 + 135), (-10, 0), (L / 2 - 150, L / 2 - 140)):                  # pillars
        for sy in (-1, 1): cube(x0, sy * (W / 2 - 16) - 4, 88, x1, sy * (W / 2 - 16) + 4, 140, m, 1.5)
    cube(-L / 2 + 120, -W / 2 + 14, 140, L / 2 - 135, W / 2 - 14, 148, m, 5, 3)                          # roof
    cube(-L / 2 + 135, W / 2 - 19, 92, -12, W / 2 - 15, 136, M["glass"], .3)                              # the one window left
    cube(-L / 2 + 140, -W / 2 + 20, 60, L / 2 - 150, W / 2 - 20, 88, M["black"], 1)                       # dark inside
    cube(-30, -40, 82, 40, 40, 110, M["vinyl"], 6, 2)                                                    # a seat back
    for sx in (-1, 1): cube(sx * L / 2 - (12 if sx > 0 else -2), -W / 2 + 4, 30, sx * L / 2 + (2 if sx > 0 else 12) - (10 if sx > 0 else 0), W / 2 - 4, 48, M["steel"], 3)  # bumpers
    for k, (sx, sy) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
        x, y = sx * (L / 2 - 75), sy * (W / 2 - 10)
        if k == 3: cyl(x, y - 6, 22, x, y + 6, 22, 16, M["rust"], 14)                                     # wheel gone: brake drum on the ground
        else: o = tyre(x, y, 30, 32, 20); o.scale = (1, 1, .85)                                          # flat tyres
def scrapheap():
    """A mound of scrap 2.6 m high: a rusty core with torn sheet lying along its slopes, beams, pipes, tyres and an old washer."""
    R = random.Random(11); mats_ = ("rust", "rust", "rust", "tin", "red2", "blue2", "cream2", "green2")
    hgt = lambda d: 260 * max(0, 1 - (d / 330) ** 1.6)
    prof = [(r, hgt(r) * R.uniform(.9, 1.0)) for r in range(330, -1, -30)]
    core = lathe(0, 0, [(330, 0)] + prof + [(0, hgt(0))], M["rust"], 28)
    for v in core.data.vertices: v.co.z += R.uniform(-.12, .12) * (v.co.z > .05); v.co.x += R.uniform(-.1, .1); v.co.y += R.uniform(-.1, .1)
    for k in range(260):
        a, d = R.uniform(0, math.tau), R.uniform(0, 1) ** .6 * 320; x, y = math.cos(a) * d, math.sin(a) * d; z = hgt(d) - R.uniform(2, 10)
        slope = math.atan(260 * 1.6 * (d / 330) ** .6 / 330) if d > 1 else 0           # tilt each piece to lie on the mound
        kind = R.random()
        if kind < .6:
            o = cube(x - R.uniform(12, 40), y - R.uniform(10, 30), z, x + R.uniform(12, 40), y + R.uniform(10, 30), z + R.uniform(1.5, 4), M[R.choice(mats_)], .6)
            c = Vector((x, y, z)) * S; o.data.transform(Matrix.Translation(-c)); o.location = c
            o.rotation_mode = "ZXY"; o.rotation_euler = (0, -slope + R.uniform(-.25, .25), a + R.uniform(-.3, .3)); o.rotation_euler.x = R.uniform(-.2, .2)
            o.rotation_mode = "XYZ"
        elif kind < .82:
            L2 = R.uniform(40, 110); b = a + math.pi / 2 + R.uniform(-.6, .6)
            cyl(x - math.cos(b) * L2, y - math.sin(b) * L2, z + 4, x + math.cos(b) * L2, y + math.sin(b) * L2, z + 4 + R.uniform(-15, 15), R.uniform(3, 7), M[R.choice(("rust", "rust", "tin"))], 8)
        elif kind < .97: tyre(x, y, z + 10, R.uniform(28, 36), 20, R.choice("XYZ"))
        else: cube(x - 30, y - 28, z - 25, x + 30, y + 28, z + R.uniform(30, 60), M[R.choice(("cream2", "rust", "green2"))], 4)
    COLL.extend([(-300, -300, 0, 300, 300, 90), (-210, -210, 0, 210, 210, 180), (-110, -110, 0, 110, 110, 255)])
def tirepile():
    R = random.Random(13)
    for sx, sy, n in ((-90, -60, 6), (0, 50, 4), (90, -40, 7), (-40, 120, 3), (120, 110, 5)):
        for k in range(n): tyre(sx + R.uniform(-4, 4), sy + R.uniform(-4, 4), 12 + k * 24, 38, 24, "Z")
    for k in range(4): tyre(-150 + k * 55, -150, 38, 38, 24, "Y")                                         # a row leaning on edge
    COLL.extend([(-140, -110, 0, 170, 170, 170)])
def fence():
    """Corrugated tin panel, 4 m x 3 m: one rippled sheet (7.6 cm waves), dented, ragged top, on two posts with rails behind. Front +Y."""
    W, H = 400, 300; R = random.Random(17); bm = bmesh.new(); nx, nz = 160, 12; rows = []
    for i in range(nx + 1):
        x = -W / 2 + W * i / nx; col = []
        top = H - 6 * abs(math.sin(i * .37)) - (14 if 96 < i < 108 else 0)
        for j in range(nz + 1):
            z = 8 + (top - 8) * j / nz; dent = -10 * math.exp(-((x - 60) ** 2 + (z - 120) ** 2) / 900)
            col.append(bm.verts.new((x * S, (2.6 * math.sin(i * math.pi / 2) + dent) * S, z * S)))
        rows.append(col)
    for i in range(nx):
        for j in range(nz): bm.faces.new((rows[i][j], rows[i + 1][j], rows[i + 1][j + 1], rows[i][j + 1]))
    o = _obj("f", bm, M["tin"]); sm = o.modifiers.new("t", "SOLIDIFY"); sm.thickness = .006
    for z in (60, H - 50): cube(-W / 2, -14, z, W / 2, -6, z + 8, M["steel"], .8)                           # rails
    for x in (-W / 2, W / 2): cube(x - 6, -18, 0, x + 6, -6, H + 20, M["rust"], 1)                           # posts
    COLL.append((-W / 2, -18, 0, W / 2, 8, H))
def crusher():
    """Car baler: yellow steel bed, three walls, a press lid lifted on four rams, control box, a flattened car waiting in it."""
    Y = M["yellow2"]
    cube(-320, -140, 0, 320, 140, 90, Y, 4, 2, col=True)                                                   # bed
    for sy in (-1, 1): cube(-320, sy * 140 - (20 if sy > 0 else 0), 90, 320, sy * 140 + (0 if sy > 0 else 20), 240, Y, 4, 2, col=True)
    cube(300, -140, 90, 320, 140, 240, Y, 4, 2, col=True)
    for x in (-260, 0, 260):                                                                                # ribs
        for sy in (-1, 1): cube(x - 10, sy * 145 - 6, 0, x + 10, sy * 145 + 6, 245, M["steel"], 1)
    for x in (-250, 250):
        for y in (-110, 110): cyl(x, y, 240, x, y, 380, 14, M["steel"], 12); cyl(x, y, 240, x, y, 300, 20, M["iron"], 12)
    cube(-300, -130, 380, 300, 130, 420, Y, 4, 2)                                                          # press lid, raised
    cube(-298, -128, 370, 298, 128, 380, M["rust"], 1)
    crushed(-60, 0, 90, 300, 150, 70, seed=61, paint="cream2")
    cube(340, 60, 0, 420, 140, 170, M["steel"], 3, col=True); cube(345, 140, 100, 415, 143, 150, M["black"], .5)   # control box
    cube(360, 141, 120, 375, 146, 135, M["red"], .5)
def junkcrane():
    """Scrapyard crane: tracked base, cab, a lattice boom raised at 55 degrees with a cable down to the magnet."""
    Y = M["yellow2"]
    for sy in (-1, 1):
        cube(-240, sy * 150 - 40, 0, 240, sy * 150 + 40, 80, M["black"], 20, 4, col=True)                 # tracks
        for k in range(7): cyl(-200 + k * 66, sy * 150 - 42, 40, -200 + k * 66, sy * 150 + 42, 40, 30, M["steel"], 12)
    cube(-200, -170, 80, 200, 170, 120, M["steel"], 3, col=True)
    cube(-200, -150, 120, 160, 150, 300, Y, 8, 3, col=True)                                               # body
    cube(40, 60, 300, 180, 150, 440, Y, 8, 3); cube(176, 66, 330, 182, 144, 430, M["glass"], .5)           # cab
    cube(-260, -140, 120, -200, 140, 260, M["iron"], 4)                                                     # counterweight
    a = math.radians(55); L = 1400; bx, bz = 120, 300
    ex, ez = bx + L * math.cos(a), bz + L * math.sin(a)
    for sy in (-45, 45):
        cyl(bx, sy, bz, ex, sy * .5, ez, 7, Y, 8)
        for k in range(12):                                                                                 # lattice
            t0, t1 = k / 12, (k + 1) / 12
            cyl(bx + L * math.cos(a) * t0, sy * (1 - .5 * t0), bz + L * math.sin(a) * t0, bx + L * math.cos(a) * t1, -sy * (1 - .5 * t1), bz + L * math.sin(a) * t1, 3, Y, 6)
    cyl(ex, 0, ez, ex, 0, 180, 2, M["iron"], 6)                                                             # cable
    lathe(ex, 0, [(0, 120), (90, 120), (95, 135), (90, 175), (20, 180), (0, 180)], M["rust"], 24)          # magnet
    crushed(ex, 0, 0, 300, 150, 90, seed=71, paint="blue2")                                                 # a car it just dropped


# ---------------------------------------------------------------- lobby START lever (zaiyh 2026-12-18: replace the Fortnite button)
def label(txt, x, y, z, size, m, depth=.6):
    """Raised letters on a plate facing +Y."""
    cu = bpy.data.curves.new("t", "FONT"); cu.body = txt; cu.size = size * S; cu.extrude = depth * S; cu.align_x = "CENTER"; cu.align_y = "CENTER"
    o = bpy.data.objects.new("t", cu); bpy.context.scene.collection.objects.link(o); o.data.materials.append(m)
    o.rotation_euler = (math.pi / 2, 0, math.pi); o.location = (x * S, y * S, z * S)          # reads from +Y
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.convert(target="MESH"); o.select_set(False)
    PARTS.append(o); return o
def lever_base(word):
    """Railway signal-box lever frame: cast-iron stand with a notched quadrant, and a brass plate with the word."""
    I = M["iron"]
    cube(-45, -35, 0, 45, 35, 12, I, 2, 2, col=True)                                    # floor plate
    for bx in (-40, 40): [cube(bx - 3, by - 3, 12, bx + 3, by + 3, 15, M["brass"], 1) for by in (-28, 28)]   # bolts
    for sx in (-1, 1):                                                                 # two cheeks: a slab up to the pivot, then the toothed quadrant on top
        cube(sx * 12 - 3, -20, 12, sx * 12 + 3, 20, 40, I, 1.5)
        for k in range(10):
            a0, a1 = math.radians(-45 + 90 * k / 10), math.radians(-45 + 90 * (k + 1) / 10); r0, r1 = 30, (44 if k % 2 else 40)   # stepped edge = the notches
            q = [(math.sin(a0) * r0, 20 + math.cos(a0) * r0), (math.sin(a1) * r0, 20 + math.cos(a1) * r0), (math.sin(a1) * r1, 20 + math.cos(a1) * r1), (math.sin(a0) * r1, 20 + math.cos(a0) * r1)]
            bm = bmesh.new(); vs = [bm.verts.new(((sx * 12 + dx) * S, y * S, z * S)) for dx in (-3, 3) for y, z in q]
            for f in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)): bm.faces.new([vs[i] for i in f])
            _obj("q", bm, I)
    cyl(-17, 0, 20, 17, 0, 20, 4, M["brass"], 14)                                      # pivot pin through both cheeks
    cube(-34, 36, 8, 34, 39, 34, M["brass"], 1.2)                                       # brass plate on the front edge
    cube(-31, 39, 11, 31, 39.6, 31, M["black"], 0)
    label(word, 0, 40.2, 21, min(13, 95 / len(word)), M["brass"])
def lever_arm():
    """The lever itself, pivot at the origin (put it at the base's pivot, 20 cm up): 1.3 m iron bar, sprung catch, worn grip."""
    I = M["iron"]
    cyl(0, 0, 0, 0, 0, 130, 4, I, 12); cube(-5, -5, -8, 5, 5, 30, I, 1)                 # bar, thick root
    lathe(0, 0, [(0, 130), (4, 130), (4.5, 132), (4.5, 150), (5, 152), (3, 156), (0, 156)], M["wood"], 16)   # grip
    cube(-2, 3, 95, 2, 8, 125, M["steel"], .6); cube(-3, 3, 120, 3, 14, 125, M["steel"], .6)   # catch handle along the front
    cyl(-6, 0, 0, 6, 0, 0, 6, M["brass"], 14)                                           # pivot boss
def lever(): lever_base("START"); lever_arm_parts(18)
def lever_arm_parts(tilt):
    n0 = len(PARTS); lever_arm(); bpy.context.view_layer.update()                     # matrix_world is stale until the scene updates
    for o in PARTS[n0:]:
        o.matrix_world = Matrix.Translation(Vector((0, 0, .2))) @ Matrix.Rotation(math.radians(-tilt), 4, "X") @ o.matrix_world
def leverbase(): lever_base("START")
def leverbase_fp(): lever_base("1ST PERSON")
def leverarm(): lever_arm(); COLL.append((-6, -6, -8, 6, 6, 156))

MODELS = {"bed": bed, "nightstand": nightstand, "wardrobe": wardrobe, "sofa": sofa, "armchair": armchair, "coffee": coffee, "fireplace": fireplace,
          "bookshelf": bookshelf, "dining": dining, "chair": chair, "desk": desk, "clock": clock,
          "hbed": hbed, "iv": iv, "monitor": monitor, "curtain": curtain, "gurney": gurney, "optable": optable, "bench": bench, "reception": reception,
          "filecab": filecab, "odesk": odesk, "ochair": ochair, "shelves": shelves, "wheelchair": wheelchair,
          "pbed": pbed, "bunk": bunk, "restraintchair": restraintchair, "toilet": toilet, "sink": sink, "foldtable": foldtable, "mattress": mattress,
          "dresser": dresser, "trunk": trunk, "covered": covered, "sideboard": sideboard, "piano": piano, "rug": rug, "lobbychair": lobbychair,
          "vending": vending, "plant": plant, "cafbench": cafbench,
          "crushcar": crushcar, "carstack": carstack, "carstack2": carstack2, "wreck": wreck, "scrapheap": scrapheap, "tirepile": tirepile,
          "fence": fence, "crusher": crusher, "junkcrane": junkcrane,
          "lever": lever, "leverbase": leverbase, "leverbase_fp": leverbase_fp, "leverarm": leverarm}

def build(name):
    bpy.ops.wm.read_factory_settings(use_empty=True); PARTS.clear(); COLL.clear(); M.clear(); mats(); MODELS[name]()
    bpy.ops.object.select_all(action="DESELECT")
    for o in PARTS: o.select_set(True)
    bpy.context.view_layer.objects.active = PARTS[0]
    for o in PARTS:
        bpy.context.view_layer.objects.active = o
        for md in list(o.modifiers):
            try: bpy.ops.object.modifier_apply(modifier=md.name)
            except RuntimeError: o.modifiers.remove(md)                       # bevel on a sliver part: keep it unbevelled
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.context.view_layer.objects.active = PARTS[0]; bpy.ops.object.join(); o = bpy.context.active_object; o.name = o.data.name = "SM_F_" + name
    for p in o.data.polygons: p.use_smooth = True
    if hasattr(o.data, "set_sharp_from_angle"): o.data.set_sharp_from_angle(angle=math.radians(50))   # hard edges stay hard, bevels and lathes stay round
    bm = bmesh.new(); bm.from_mesh(o.data); uv = bm.loops.layers.uv.verify()       # box UVs in world cm, scaled per material
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)                              # lathes (tyres) spin out inside-out: UEFN culls their fronts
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
