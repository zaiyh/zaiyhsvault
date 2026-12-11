"""Shared helpers for the Blender world scripts (Grandma Blueberry and later films).
Import from a set script:  sys.path.insert(0, os.path.dirname(__file__)); from wkit import *
Textures and models come from the CC0 Poly Haven library fetched by scripts/blender/fetch_polyhaven.py."""
import bpy, bmesh, math, os, sys

VAULT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
LIB = os.path.abspath(os.path.join(VAULT, "..", "assets", "polyhaven"))
BLOXY = True   # Roblox-style: flat plastic surfaces and block-built props (bloxy.py) instead of photo-real ones
hexc = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5))   # sRGB hex -> linear

def args(default_out):
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    return os.path.abspath(a[0] if a else default_out), int(a[1]) if len(a) > 1 else 50

def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene

def mat(name, color, rough=0.8, emit=None, strength=0.0, noise=0.0, bump=0.0):
    """procedural material: flat colour, or two tones mixed by noise (dust, uneven paint)"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    if noise:
        tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 8.0
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].color = [max(0, c * (1 - noise)) for c in color[:3]] + [1]
        ramp.color_ramp.elements[1].color = list(color[:3]) + [1]
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
            nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    else:
        b.inputs["Base Color"].default_value = list(color[:3]) + [1]
    if emit:
        b.inputs["Emission Color"].default_value = list(emit) + [1]; b.inputs["Emission Strength"].default_value = strength
    return m

def tmat(name, tex, size=2.0, tint=None, tint_amt=0.6, bump=1.0, rough_mul=1.0):
    """textured material from the library, box-projected in object space (no UVs needed): `size` metres per tile.
    `tint` multiplies the colour (pastel walls from one plaster texture); missing textures fall back to flat tint."""
    d = os.path.join(LIB, "textures", tex); f = lambda k: os.path.join(d, f"{tex}_{k}_1k.jpg")
    if not os.path.exists(f("diff")):
        print(f"wkit: texture {tex} not in library, flat colour used"); return mat(name, tint or (0.6, 0.6, 0.6), 0.85, noise=0.2)
    if BLOXY: return _plastic(name, f, size, tint, tint_amt)
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / size,) * 3
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    def img(k, non_color):
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f(k), check_existing=True)
        t.projection = "BOX"; t.projection_blend = 0.25
        if non_color: t.image.colorspace_settings.name = "Non-Color"
        nt.links.new(mp.outputs["Vector"], t.inputs["Vector"]); return t
    col = img("diff", False).outputs["Color"]
    if tint:
        mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"; mix.inputs["Factor"].default_value = tint_amt
        nt.links.new(col, mix.inputs["A"]); mix.inputs["B"].default_value = list(tint) + [1]; col = mix.outputs["Result"]
    nt.links.new(col, b.inputs["Base Color"])
    if os.path.exists(f("rough")):
        r = img("rough", True); mr = nt.nodes.new("ShaderNodeMath"); mr.operation = "MULTIPLY"; mr.inputs[1].default_value = rough_mul
        nt.links.new(r.outputs["Color"], mr.inputs[0]); nt.links.new(mr.outputs["Value"], b.inputs["Roughness"])
    if os.path.exists(f("nor_gl")) and bump:
        n = img("nor_gl", True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = bump
        nt.links.new(n.outputs["Color"], nm.inputs["Color"]); nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    return m

def _plastic(name, f, size, tint, tint_amt):
    """Roblox-style material: one clean colour (the texture's average, tinted) with the texture only as a faint
    grey overlay and a shallow bump, so brick, cobble and wood still read but the surface looks like plastic"""
    import numpy as np
    im = bpy.data.images.load(f("diff"), check_existing=True); px = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(px)
    mean = px.reshape(-1, 4)[:, :3].mean(0)
    base = [m_ * (1 - tint_amt + tint_amt * t_) for m_, t_ in zip(mean, tint)] if tint else list(mean)
    lum = sum(base) / 3; base = [min(1.0, lum + (c - lum) * 1.35) * 1.15 for c in base]   # a little brighter and more saturated
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / size,) * 3
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = im; t.projection = "BOX"; t.projection_blend = 0.25; nt.links.new(mp.outputs["Vector"], t.inputs["Vector"])
    bw = nt.nodes.new("ShaderNodeRGBToBW"); nt.links.new(t.outputs["Color"], bw.inputs["Color"])
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "OVERLAY"; mix.inputs["Factor"].default_value = 0.65
    mix.inputs["A"].default_value = base + [1]; nt.links.new(bw.outputs["Val"], mix.inputs["B"]); nt.links.new(mix.outputs["Result"], b.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.45; nt.links.new(bw.outputs["Val"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = 0.6
    return m

def _world(o):
    """o's world matrix from its own parent chain (what view_layer.update() would compute), or None when the chain has
    constraints or a non-object parent: then only a full update is right"""
    if o.constraints or o.parent_type != "OBJECT": return None
    if o.parent is None: return o.matrix_basis.copy()
    pw = _world(o.parent)
    return None if pw is None else pw @ o.matrix_parent_inverse @ o.matrix_basis

def _link_parent(o, parent):
    if parent:
        # the parent's world matrix must be current, or the child is placed wrong. A full view_layer.update() per call
        # was 62% of a set build (836 calls x 0.27 s on 17k objects); the parent chain alone gives the same matrix
        pw = _world(parent)
        if pw is None: bpy.context.view_layer.update(); pw = parent.matrix_world
        o.parent = parent; o.matrix_parent_inverse = pw.inverted()
    return o

def box(name, size, loc, m, rot=(0, 0, 0), bevel=0.04, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size; bpy.ops.object.transform_apply(scale=True)
    if bevel: bv = o.modifiers.new("bevel", "BEVEL"); bv.width = bevel; bv.segments = 2
    o.data.materials.append(m); return _link_parent(o, parent)

def cyl(name, r, h, loc, m, rot=(0, 0, 0), verts=12, parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name; o.data.materials.append(m); return _link_parent(o, parent)

def prism(name, w, d, h, loc, m, rot_z=0.0, parent=None):
    """gable roof: ridge along local y, solidified"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    v = [bm.verts.new(p) for p in ((-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (0, -d / 2, h), (-w / 2, d / 2, 0), (w / 2, d / 2, 0), (0, d / 2, h))]
    for fc in ((0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (0, 2, 5, 3)): bm.faces.new([v[i] for i in fc])
    bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (0, 0, rot_z); me.materials.append(m)
    s = o.modifiers.new("thick", "SOLIDIFY"); s.thickness = 0.18
    return _link_parent(o, parent)

def light(name, kind, loc, color, energy, size=0.3, rot=(0, 0, 0)):
    L = bpy.data.lights.new(name, kind); L.color = color; L.energy = energy
    if kind == "AREA": L.size = size
    elif kind in ("POINT", "SPOT"): L.shadow_soft_size = size
    o = bpy.data.objects.new(name, L); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    return o

_MODELS = {}   # name -> the objects of its first glTF import (model() copies them after that)
def _cached(name):
    try: return name in _MODELS and all(o.name in bpy.data.objects for o in _MODELS[name])
    except ReferenceError: return False   # the first import was deleted: import again
def model(name, loc, rot_z=0.0, height=None, scale=1.0, real=False):
    """import a library model (glTF), grouped under one empty; `height` (m) rescales it to that height.
    With BLOXY on, the blocky build is used unless real=True: small detailed props may look realistic, the world stays blocky"""
    before = set(bpy.context.scene.objects); new = None
    import bloxy
    if BLOXY and not real and name in bloxy.BUILD: bloxy.BUILD[name]()
    elif _cached(name):
        # import once, copy after: a set imported the same glTF 40-60 times (~3.5 s each). The copies share the mesh and
        # materials of the first import (no caller edits them, they only move, scale or parent), so the pixels are the same
        src = _MODELS[name]; m = {}
        for o in src:
            c = o.copy(); m[o] = c
            for coll in o.users_collection: coll.objects.link(c)
        for o, c in m.items(): c.parent = m.get(o.parent)   # top-level ones get the new root below
        new = list(m.values())
    else:
        if BLOXY and not real: print(f"wkit: no blocky build for {name}, photo-real model used")
        d = os.path.join(LIB, "models", name); g = [f for f in os.listdir(d) if f.endswith(".gltf")] if os.path.isdir(d) else []
        if not g: print(f"wkit: model {name} not in library"); return None
        bpy.ops.import_scene.gltf(filepath=os.path.join(d, g[0]))
        _MODELS[name] = [o for o in bpy.context.scene.objects if o not in before]
    if new is None: new = [o for o in bpy.context.scene.objects if o not in before]
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    for o in new:
        if o.parent is None: o.parent = root
    if height:
        bpy.context.view_layer.update()
        zs = [(o.matrix_world @ v.co).z for o in new if o.type == "MESH" for v in o.data.vertices]
        if zs: scale = height / max(1e-6, max(zs) - min(zs))
    root.scale = (scale,) * 3; root.location = loc; root.rotation_euler = (0, 0, rot_z)
    return root

def bbox(root):
    """world-space (min, max) corners of everything under `root`"""
    bpy.context.view_layer.update(); from mathutils import Vector
    ps = [o.matrix_world @ Vector(c) for o in root.children_recursive if o.type == "MESH" for c in o.bound_box]
    return tuple(min(p[i] for p in ps) for i in range(3)), tuple(max(p[i] for p in ps) for i in range(3))

def ground(root, z=0.0):
    """drop a model so its lowest point sits at height z"""
    (_, _, z0), _ = bbox(root); root.location.z += z - z0; return root

def banner_mat():
    """the mayor's banner: his smiling face in deep blue on cream, a red slogan band (map it on a plane 1:2)"""
    import numpy as np
    W, Hh = 256, 512
    img = bpy.data.images.new("banner", W, Hh); px = np.zeros((Hh, W, 4), np.float32); px[..., :3] = (0.93, 0.88, 0.76); px[..., 3] = 1
    yy, xx = np.mgrid[0:Hh, 0:W]; cxp, cyp = W / 2, Hh * 0.58
    px[(xx - cxp) ** 2 + (yy - cyp) ** 2 < (W * 0.36) ** 2, :3] = (0.05, 0.10, 0.45)
    for ex in (-0.13, 0.13): px[(xx - cxp - ex * W) ** 2 + (yy - cyp - 0.06 * Hh) ** 2 < (W * 0.035) ** 2, :3] = 0.97
    r = np.hypot(xx - cxp, yy - cyp + 0.02 * Hh); ang = np.arctan2(yy - cyp + 0.02 * Hh, xx - cxp)
    px[(np.abs(r - W * 0.2) < W * 0.025) & (ang < -0.5) & (ang > -2.64), :3] = 0.97
    px[int(Hh * 0.08):int(Hh * 0.16), int(W * 0.15):int(W * 0.85), :3] = (0.55, 0.12, 0.10)
    img.pixels = px.ravel()
    bm_ = mat("banner", (1, 1, 1), 0.9); nt = bm_.node_tree; t = nt.nodes.new("ShaderNodeTexImage"); t.image = img
    nt.links.new(t.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
    nt.links.new(t.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Emission Color"]); nt.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.35   # his blue holds in any light
    return bm_

def text(body, loc, size, m, rot_z=0.0, extrude=0.004, align="CENTER"):
    """upright text facing -y (turn with rot_z): blackboard chalk, labels, name lists"""
    cu = bpy.data.curves.new("txt", "FONT"); cu.body = body; cu.size = size; cu.extrude = extrude; cu.align_x = align
    o = bpy.data.objects.new("txt", cu); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (math.pi / 2, 0, rot_z); cu.materials.append(m); return o

def drop_mesh(name, size, loc, m, rot=(0, 0, 0)):
    """the mayor's blue drop: a flat teardrop sticker (point up), `size` = height in metres"""
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    # pear curve: point at t=0 (top), round belly at t=pi (bottom)
    pts = [(0.5 * math.sin(t) * math.sin(t / 2), 0.5 * math.cos(t)) for t in (i / 32 * 2 * math.pi for i in range(32))]
    vs = [bm.verts.new((x * size, 0, z * size)) for x, z in pts]; bm.faces.new(vs); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    me.materials.append(m); s = o.modifiers.new("thick", "SOLIDIFY"); s.thickness = size * 0.06
    return o

def render(out, scale, cam_obj, res=(1080, 1920), samples=64, exposure=0.0, save_blend=True):
    scn = setup(scale, cam_obj, res, samples, exposure); r = scn.render
    os.makedirs(os.path.dirname(out), exist_ok=True); r.filepath = out; bpy.ops.render.render(write_still=True)
    if save_blend: bpy.ops.wm.save_as_mainfile(filepath=os.path.splitext(out)[0] + ".blend")
    print("WROTE", out)

def setup(scale, cam_obj, res=(1080, 1920), samples=64, exposure=0.0):
    """the studio look (EEVEE, AgX Punchy, bloom) on the scene; shared by stills and scripts/blender/render_video.py"""
    scn = bpy.context.scene; scn.camera = cam_obj
    try:   # compile EEVEE shaders in 4 worker processes, not one thread: a shot spent ~90 s on one CPU core with the GPU idle. Same pixels.
        ps = bpy.context.preferences.system
        if ps.shader_compilation_method != "SUBPROCESS": ps.shader_compilation_method = "SUBPROCESS"; ps.gpu_shader_workers = 4
    except (AttributeError, TypeError): pass
    for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try: scn.render.engine = eng; break
        except TypeError: pass
    r = scn.render; r.resolution_x, r.resolution_y = res; r.resolution_percentage = scale
    scn.view_settings.view_transform = "AgX"; scn.view_settings.exposure = exposure
    looks = [i.identifier for i in scn.view_settings.bl_rna.properties["look"].enum_items]
    scn.view_settings.look = next((l for l in looks if "Punchy" in l), next((l for l in looks if "Medium High Contrast" in l), "None"))   # saturated, like the reference
    ee = scn.eevee
    for k, v in (("taa_render_samples", samples), ("use_shadows", True), ("use_volumetric_shadows", True), ("volumetric_end", 160.0), ("use_raytracing", True), ("shadow_pool_size", "2048")):
        try:
            if hasattr(ee, k): setattr(ee, k, v)   # shadow pool: the full-size parlour overflowed the default; the royals palace and rage sets overflowed 1024 (5009/4096 pages) and the dropped pages flickered frame to frame (zaiyh 2026-12-11)
        except TypeError: pass
    _bloom(scn)
    return scn

def _bloom(scn, strength=0.5):
    """glow around lamps, screens and windows, as in the reference renders (compositor Glare, Blender 4 or 5 API)"""
    try:
        if hasattr(scn, "compositing_node_group"):
            ng = bpy.data.node_groups.new("comp", "CompositorNodeTree"); scn.compositing_node_group = ng
            ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor"); out = ng.nodes.new("NodeGroupOutput")
        else:
            scn.use_nodes = True; ng = scn.node_tree; ng.nodes.clear(); out = ng.nodes.new("CompositorNodeComposite")
        rl = ng.nodes.new("CompositorNodeRLayers"); g = ng.nodes.new("CompositorNodeGlare")
        for k, v in (("Type", "Bloom"), ("Threshold", 1.0), ("Strength", strength), ("Size", 0.7), ("Quality", "High")):
            try:
                if k in g.inputs: g.inputs[k].default_value = v
                else: setattr(g, {"Type": "glare_type", "Quality": "quality"}.get(k, k.lower()), v.upper() if isinstance(v, str) else v)
            except Exception as e: print("wkit: glare", k, e)
        ng.links.new(rl.outputs["Image"], g.inputs["Image"]); ng.links.new(g.outputs["Image"], out.inputs[0])
    except Exception as e: print("wkit: bloom skipped", e)

def camera(loc, aim, lens=32, fstop=2.8):
    """camera tracking `aim`; focus is on the aim point with a shallow depth of field (soft background, as in the reference)"""
    cam = bpy.data.cameras.new("cam"); cam.lens = lens; co = bpy.data.objects.new("cam", cam); bpy.context.scene.collection.objects.link(co)
    co.location = loc; t = bpy.data.objects.new("aim", None); bpy.context.scene.collection.objects.link(t); t.location = aim
    if fstop: cam.dof.use_dof = True; cam.dof.focus_object = t; cam.dof.aperture_fstop = fstop
    tr = co.constraints.new("TRACK_TO"); tr.target = t; tr.track_axis = "TRACK_NEGATIVE_Z"; tr.up_axis = "UP_Y"
    return co
