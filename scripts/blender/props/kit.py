"""Shared kit for Blender-built Roblox props (Old Souls style: bevelled, painted, baked shading).

A prop is a module in this folder with `def make(k)` that builds pieces with the helpers below. run.py builds,
bakes and exports any number of props in one Blender run, into library/props/<name>/:
  <name>.glb   one mesh + baked 1024 texture (base colour x ambient occlusion). Studio: File > Import, tick Anchored.
  <name>_color.png, preview.png
Units are studs (1 Blender unit = 1 stud), Z up, ground at 0, front faces -Y. Character is about 5 studs tall.
"""
import bpy, bmesh, math, random, struct, zlib
import numpy as np
from mathutils import Vector, Matrix, noise

TEX = 1024


def T(x, y, z): return Matrix.Translation((x, y, z))
def R(axis, deg): return Matrix.Rotation(math.radians(deg), 4, axis)


# ---------- materials (procedural, baked to one atlas) ----------
def _attr(nt, n, kind="Vector"):
    a = nt.nodes.new("ShaderNodeAttribute"); a.attribute_name = n; return a.outputs[kind]

def _ramp(nt, fac, c0, c1):
    r = nt.nodes.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].color = (*c0, 1); r.color_ramp.elements[1].color = (*c1, 1)
    nt.links.new(fac, r.inputs[0]); return r.outputs[0]

def _noise(nt, vec, scale, detail=6, stretch=(1, 1, 1)):
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = stretch
    nt.links.new(vec, mp.inputs[0])
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale
    n.inputs["Detail"].default_value = detail
    nt.links.new(mp.outputs[0], n.inputs["Vector"]); return n.outputs["Fac"]

def _mix(nt, a, b, fac, mode="MIX"):
    m = nt.nodes.new("ShaderNodeMix"); m.data_type = "RGBA"; m.blend_type = mode
    if isinstance(fac, float): m.inputs[0].default_value = fac
    else: nt.links.new(fac, m.inputs[0])
    for i, v in ((6, a), (7, b)):
        if isinstance(v, tuple): m.inputs[i].default_value = (*v, 1)
        else: nt.links.new(v, m.inputs[i])
    return m.outputs[2]

def _range(nt, src, a, b, lo, hi):
    m = nt.nodes.new("ShaderNodeMapRange"); nt.links.new(src, m.inputs[0])
    m.inputs[1].default_value, m.inputs[2].default_value = a, b
    m.inputs[3].default_value, m.inputs[4].default_value = lo, hi
    return m.outputs[0]

def _wood(dark, light, edge):
    def b(nt, bsdf):
        v = _attr(nt, "lco")
        base = _ramp(nt, _noise(nt, v, 1.4, 8, (0.35, 7.0, 7.0)), dark, light)   # streaks along the plank
        base = _mix(nt, base, tuple(c * 0.75 for c in light), _noise(nt, v, 0.6, 3), "MULTIPLY")
        t = _range(nt, _attr(nt, "rnd", "Fac"), 0, 1, 0.8, 1.15)                 # each board a bit different
        g = nt.nodes.new("ShaderNodeCombineColor")
        for i in range(3): nt.links.new(t, g.inputs[i])
        base = _mix(nt, base, g.outputs[0], 1.0, "MULTIPLY")
        pt = nt.nodes.new("ShaderNodeNewGeometry").outputs["Pointiness"]          # worn, lighter edges
        base = _mix(nt, base, edge, _range(nt, pt, 0.52, 0.62, 0.0, 0.45))
        nt.links.new(base, bsdf.inputs["Base Color"])
    return b

def _metal(nt, bsdf):
    v = _attr(nt, "lco")
    base = _ramp(nt, _noise(nt, v, 5, 6), (0.018, 0.018, 0.02), (0.06, 0.055, 0.05))
    rust = _range(nt, _noise(nt, v, 2.5, 4), 0.55, 0.72, 0, 1)
    nt.links.new(_mix(nt, base, (0.16, 0.055, 0.02), rust), bsdf.inputs["Base Color"])

def _flat(c0, c1, scale):
    def b(nt, bsdf):
        nt.links.new(_ramp(nt, _noise(nt, _attr(nt, "lco"), scale, 6), c0, c1), bsdf.inputs["Base Color"])
    return b

MAT_DEFS = {
    "wood": _wood((0.16, 0.075, 0.032), (0.40, 0.21, 0.10), (0.55, 0.36, 0.20)),
    "darkwood": _wood((0.06, 0.03, 0.014), (0.17, 0.09, 0.045), (0.28, 0.17, 0.09)),
    "metal": _metal,
    "brass": _flat((0.22, 0.12, 0.03), (0.45, 0.28, 0.08), 5),
    "leather": _flat((0.03, 0.014, 0.008), (0.075, 0.038, 0.02), 4),
    "cloth": _flat((0.30, 0.24, 0.16), (0.50, 0.42, 0.30), 9),
    "dirt": _flat((0.045, 0.026, 0.014), (0.12, 0.07, 0.035), 7),
    "stone": _flat((0.09, 0.085, 0.08), (0.24, 0.22, 0.2), 6),
    "glass": _flat((0.95, 0.62, 0.22), (1.0, 0.82, 0.45), 3),    # lit lantern glass
    "rock": _flat((0.10, 0.085, 0.07), (0.22, 0.19, 0.16), 4),
    "ground": _flat((0.07, 0.05, 0.035), (0.14, 0.10, 0.07), 5),
    "redmetal": _flat((0.30, 0.03, 0.02), (0.45, 0.06, 0.04), 5),
    "darkmetal": _flat((0.02, 0.02, 0.025), (0.06, 0.06, 0.07), 5),
    "eyeglow": _flat((1.0, 0.75, 0.15), (1.0, 0.9, 0.4), 3),
    "gold": _flat((0.45, 0.30, 0.06), (0.75, 0.55, 0.15), 5),
    "mushcap": _flat((0.05, 0.30, 0.28), (0.10, 0.45, 0.40), 5),
    "mushglow": _flat((0.4, 1.0, 0.85), (0.6, 1.0, 0.9), 3),
    "stem": _flat((0.65, 0.58, 0.45), (0.80, 0.72, 0.58), 6),
    "redcloth": _flat((0.25, 0.02, 0.03), (0.40, 0.05, 0.06), 8),
    "marble": _flat((0.70, 0.68, 0.64), (0.85, 0.83, 0.80), 6),
    "leaf": _flat((0.05, 0.16, 0.03), (0.10, 0.28, 0.06), 5),
    "bark": _flat((0.10, 0.06, 0.03), (0.18, 0.11, 0.06), 6),
    "roof": _flat((0.05, 0.07, 0.15), (0.09, 0.12, 0.24), 5),
    "paintred": _flat((0.55, 0.04, 0.04), (0.62, 0.06, 0.05), 4),
    "cream": _flat((0.80, 0.68, 0.60), (0.86, 0.74, 0.66), 4),
    "navy": _flat((0.06, 0.09, 0.20), (0.08, 0.12, 0.25), 4),
    "steel": _flat((0.55, 0.53, 0.58), (0.65, 0.63, 0.68), 4),
    "cyan": _flat((0.15, 0.6, 0.75), (0.2, 0.7, 0.85), 3),
    "plaster": _flat((0.78, 0.72, 0.60), (0.85, 0.79, 0.67), 5),
    "plaster2": _flat((0.80, 0.62, 0.38), (0.86, 0.68, 0.44), 5),
    "rooftile": _flat((0.40, 0.09, 0.05), (0.50, 0.13, 0.07), 5),
    "window": _flat((0.05, 0.08, 0.14), (0.08, 0.12, 0.2), 4),
    "brick": _flat((0.28, 0.10, 0.06), (0.36, 0.14, 0.08), 5),
    "water": _flat((0.10, 0.30, 0.55), (0.15, 0.40, 0.65), 3),
    "white": _flat((0.86, 0.84, 0.80), (0.9, 0.88, 0.84), 3),
    "pink": _flat((0.85, 0.25, 0.45), (0.9, 0.35, 0.55), 3),
    "void": _flat((0.01, 0.01, 0.015), (0.02, 0.02, 0.03), 3),
    "inkwhite": _flat((0.85, 0.85, 0.88), (0.9, 0.9, 0.92), 3),
    "spacecloth": _flat((0.02, 0.025, 0.07), (0.04, 0.05, 0.12), 3),
    "leaf2": _flat((0.06, 0.16, 0.04), (0.08, 0.2, 0.05), 4),
    "pine": _flat((0.03, 0.1, 0.05), (0.04, 0.13, 0.06), 4),
    "gunmetal": _flat((0.09, 0.1, 0.11), (0.13, 0.14, 0.16), 4),
    "lightline": _flat((0.6, 0.85, 1.0), (0.7, 0.9, 1.0), 3),
}
# One More Second (2026-12-22): flat painted colours for rigged props (the device, the car). Previews use ROBLOX below.
for _n in ("ringsteel", "chrome", "black", "rubber", "carteal", "lamp", "taillight", "amber", "seat", "screenglass", "plate", "carglass", "trim"):
    MAT_DEFS[_n] = _flat((0.3, 0.3, 0.3), (0.35, 0.35, 0.35), 4)


# Memory Shop (2026-12-25): the memory jar, its marbles and the luggage-tag notes.
for _n in ("jarglass", "paper", "memgold", "memamber", "mempearl", "memblue", "twine", "crust", "flour"):
    MAT_DEFS[_n] = _flat((0.3, 0.3, 0.3), (0.35, 0.35, 0.35), 4)


class Kit:
    """Fresh scene + helpers for one prop. Every helper returns the piece; all pieces get joined at the end."""

    def __init__(self, seed):
        random.seed(seed)
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.sc = bpy.context.scene
        self.pieces = []
        self.mats = {}

    def mat(self, name):
        if name not in self.mats:
            m = bpy.data.materials.new(name); m.use_nodes = True
            MAT_DEFS[name](m.node_tree, m.node_tree.nodes["Principled BSDF"]); self.mats[name] = m
        return self.mats[name]

    # --- core ---
    def finish(self, ob, mat, M, bevel=0.045, seg=3, grain="X", smooth=True):
        if bevel:
            b = ob.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = seg
            b.limit_method = "ANGLE"; b.angle_limit = math.radians(40); b.harden_normals = True
        if smooth: ob.data.shade_smooth()
        else: ob.data.shade_flat()
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
        ob.modifiers.clear(); ob.data = me
        n = len(me.vertices); co = np.empty(n * 3); me.vertices.foreach_get("co", co)
        lco = co.reshape(n, 3)[:, {"X": [0, 1, 2], "Y": [1, 0, 2], "Z": [2, 0, 1]}[grain]] + random.random() * 9
        me.attributes.new("lco", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", lco.ravel())
        me.attributes.new("rnd", "FLOAT", "POINT").data.foreach_set("value", [random.random()] * n)
        me.materials.append(self.mat(mat)); ob.matrix_world = M
        self.pieces.append(ob); return ob

    def _obj(self, name, bm):
        me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
        ob = bpy.data.objects.new(name, me); self.sc.collection.objects.link(ob); return ob

    # --- shapes ---
    def box(self, size, mat, M, bevel=0.045, seg=3, grain="X"):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
        return self.finish(self._obj("box", bm), mat, M, bevel, seg, grain)

    def cyl(self, r, depth, mat, M, segs=24, bevel=0.03, grain="Z", r2=None):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=r, radius2=r if r2 is None else r2, depth=depth)
        return self.finish(self._obj("cyl", bm), mat, M, bevel, 2, grain)

    def lathe(self, profile, mat, M, segs=28, groove=0.0, bevel=0.0, grain="Z"):
        """Solid of revolution from [(radius, z), ...] bottom to top, capped. groove>0 pulls every other
        column inward by that fraction, which reads as barrel staves."""
        bm = bmesh.new(); rings = []
        for r, z in profile:
            ring = []
            for i in range(segs):
                a = 2 * math.pi * i / segs; rr = r * (1 - groove if (groove and i % 2) else 1)
                ring.append(bm.verts.new((rr * math.cos(a), rr * math.sin(a), z)))
            rings.append(ring)
        for lo, hi in zip(rings, rings[1:]):
            for i in range(segs):
                j = (i + 1) % segs; bm.faces.new((lo[i], lo[j], hi[j], hi[i]))
        bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return self.finish(self._obj("lathe", bm), mat, M, bevel, 2, grain)

    def torus(self, R_, r, mat, M, segs=40):
        bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, major_segments=segs, minor_segments=10)
        ob = bpy.context.active_object; ob.select_set(False)
        return self.finish(ob, mat, M, 0, 0, "X")

    def ball(self, r, mat, M, sub=2, squash=(1, 1, 1), bumps=0.0):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
        for v in bm.verts:
            v.co += v.co.normalized() * bumps * noise.noise(v.co * 3.1)
            v.co = Vector((v.co.x * squash[0], v.co.y * squash[1], v.co.z * squash[2]))
        return self.finish(self._obj("ball", bm), mat, M, 0, 0, "X")

    def surface(self, us, vs, fn, mat, down=False):
        """Faceted sheet: fn(u, v) -> (x, y, z) for each grid point. Faces point +Z/-Y as built; down=True flips them."""
        bm = bmesh.new()
        g = [[bm.verts.new(fn(u, v)) for u in us] for v in vs]
        for j in range(len(vs) - 1):
            for i in range(len(us) - 1):
                f = bm.faces.new((g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i]))
                if down: f.normal_flip()
        bmesh.ops.triangulate(bm, faces=bm.faces)
        return self.finish(self._obj("surf", bm), mat, Matrix(), 0, 0, "X", smooth=False)

    def rock(self, r, M, mat="rock", squash=(1, 1, 1)):
        """Low-poly faceted boulder."""
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
        for v in bm.verts:
            v.co *= 1 + 0.28 * noise.noise(v.co * 1.7 + Vector((random.random() * 50, 0, 0)))
            v.co = Vector((v.co.x * squash[0], v.co.y * squash[1], v.co.z * squash[2]))
        return self.finish(self._obj("rock", bm), mat, M, 0, 0, "X", smooth=False)

    @staticmethod
    def frame(p0, p1):
        p0, p1 = Vector(p0), Vector(p1); d = p1 - p0
        up = "Z" if abs(d.normalized().z) < 0.95 else "Y"
        return Matrix.Translation((p0 + p1) / 2) @ d.to_track_quat("X", up).to_matrix().to_4x4(), d.length

    def beam(self, p0, p1, w, h, mat, **k):
        M, L = self.frame(p0, p1); return self.box((L, w, h), mat, M, **k)

    def rod(self, p0, p1, r, mat, **k):
        M, L = self.frame(p0, p1); return self.cyl(r, L, mat, M @ R("Y", 90), **k)

    def nail(self, p, r=0.045): return self.ball(r, "metal", T(*p), sub=1)


# ---------- Roblox-native export: one mesh per material, no painted texture ----------
# Studio gives each piece a real Roblox material + colour (zaiyh: "these models have to look like Roblox").
ROBLOX = {  # kit material -> (Roblox Enum.Material name, sRGB colour)
    "wood": ("Wood", (163, 113, 74)), "darkwood": ("Wood", (105, 72, 48)), "metal": ("Metal", (72, 72, 76)),
    "brass": ("Metal", (180, 140, 60)), "leather": ("Fabric", (70, 45, 30)), "cloth": ("Fabric", (190, 170, 130)),
    "dirt": ("Ground", (110, 80, 55)), "stone": ("Slate", (120, 115, 110)), "glass": ("Neon", (255, 200, 120)),
    "rock": ("Rock", (118, 104, 90)), "ground": ("Ground", (96, 78, 60)),
    "redmetal": ("Metal", (150, 38, 30)), "darkmetal": ("Metal", (42, 42, 48)), "eyeglow": ("Neon", (255, 205, 70)),
    "gold": ("Metal", (210, 165, 60)), "mushcap": ("SmoothPlastic", (60, 150, 140)), "mushglow": ("Neon", (130, 240, 210)),
    "stem": ("SmoothPlastic", (225, 208, 175)), "redcloth": ("Fabric", (140, 28, 34)), "marble": ("Marble", (228, 222, 212)),
    "leaf": ("Grass", (78, 128, 52)), "bark": ("Wood", (92, 64, 44)), "roof": ("Slate", (58, 68, 104)),
    "paintred": ("SmoothPlastic", (200, 42, 40)), "cream": ("SmoothPlastic", (236, 214, 200)), "navy": ("SmoothPlastic", (62, 80, 120)),
    "steel": ("SmoothPlastic", (196, 190, 200)), "cyan": ("Neon", (90, 205, 225)),
    "plaster": ("Plaster", (236, 226, 204)), "plaster2": ("Plaster", (240, 205, 150)), "rooftile": ("ClayRoofTiles", (176, 84, 62)),
    "window": ("Glass", (70, 95, 130)), "brick": ("Brick", (150, 86, 66)), "water": ("Glass", (90, 160, 210)),
    "white": ("SmoothPlastic", (242, 238, 230)), "pink": ("SmoothPlastic", (236, 120, 160)),
    "void": ("SmoothPlastic", (8, 8, 12)), "inkwhite": ("Neon", (235, 235, 240)),
    "spacecloth": ("Neon", (14, 16, 40)),
    "leaf2": ("Grass", (58, 104, 40)), "pine": ("Grass", (40, 82, 50)),
    "gunmetal": ("Metal", (92, 96, 106)), "lightline": ("Neon", (170, 225, 255)),
    "ringsteel": ("Metal", (186, 190, 200)), "chrome": ("Metal", (205, 208, 214)), "black": ("SmoothPlastic", (18, 18, 22)),
    "rubber": ("Plastic", (30, 30, 33)), "carteal": ("SmoothPlastic", (24, 82, 90)), "lamp": ("Neon", (255, 244, 214)),
    "taillight": ("SmoothPlastic", (170, 26, 30)), "amber": ("SmoothPlastic", (236, 150, 40)), "seat": ("Fabric", (150, 112, 78)),
    "screenglass": ("Glass", (16, 22, 30)), "plate": ("SmoothPlastic", (232, 228, 214)), "carglass": ("Glass", (150, 180, 190)),
    "trim": ("SmoothPlastic", (40, 42, 46)),
    "jarglass": ("Glass", (205, 228, 226)), "paper": ("SmoothPlastic", (240, 230, 205)), "twine": ("Fabric", (176, 146, 100)),
    "memgold": ("Neon", (255, 200, 95)), "memamber": ("Neon", (255, 160, 80)), "mempearl": ("Neon", (255, 236, 200)),
    "memblue": ("Neon", (36, 62, 160)), "crust": ("SmoothPlastic", (198, 128, 62)), "flour": ("SmoothPlastic", (240, 214, 164)),
}


def export_parts(k, name, out, uv_studs=4.0):
    """Rigged props (One More Second, 2026-12-22): one mesh per MOVING PART and material, so Studio can hinge them.
    A prop module tags pieces with piece["part"] = "ring1" (untagged pieces are part "body") and may set
    k.pivots = {"ring1": {"at": (x, y, z), "axis": (x, y, z)}}. Writes <name>_parts.glb (meshes named part__material),
    <name>_parts.json ({"meshes": {mesh: [RobloxMaterial, [r, g, b], part]}, "pivots": {...}}) and preview_parts.png."""
    import json
    out.mkdir(parents=True, exist_ok=True); sc = k.sc
    groups = {}
    for p in k.pieces:
        groups.setdefault((p.get("part", "body"), p.data.materials[0].name.split(".")[0]), []).append(p)
    parts, meta, tris = [], {}, 0
    for (part, mat), obs in groups.items():
        for o in bpy.context.view_layer.objects: o.select_set(o in obs)
        bpy.context.view_layer.objects.active = obs[0]
        if len(obs) > 1: bpy.ops.object.join()
        ob = bpy.context.active_object; ob.name = ob.data.name = f"{part}__{mat}"
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.cube_project(cube_size=uv_studs, scale_to_bounds=False, correct_aspect=False)
        bpy.ops.object.mode_set(mode="OBJECT")
        ob.data.calc_loop_triangles(); n = len(ob.data.loop_triangles); tris += n
        assert n <= 20000, (name, part, mat, n)
        rm, rgb = ROBLOX[mat]
        m = bpy.data.materials.new(ob.name + "_flat"); m.use_nodes = True
        bs = m.node_tree.nodes["Principled BSDF"]
        bs.inputs["Base Color"].default_value = (*[((c / 255) ** 2.2) for c in rgb], 1)
        bs.inputs["Roughness"].default_value = 0.3 if rm == "Metal" else 0.55
        bs.inputs["Metallic"].default_value = 0.8 if rm == "Metal" else 0.0
        if rm == "Neon": bs.inputs["Emission Color"].default_value = (*[((c / 255) ** 2.2) for c in rgb], 1); bs.inputs["Emission Strength"].default_value = 2.0
        if mat == "carglass": bs.inputs["Alpha"].default_value = 0.35
        ob.data.materials.clear(); ob.data.materials.append(m)
        parts.append(ob); meta[ob.name] = [rm, list(rgb), part]
    for o in bpy.context.view_layer.objects: o.select_set(o in parts)
    bpy.ops.export_scene.gltf(filepath=str(out / f"{name}_parts.glb"), export_format="GLB", use_selection=True, export_materials="NONE")
    (out / f"{name}_parts.json").write_text(json.dumps({"meshes": meta, "pivots": getattr(k, "pivots", {})}, indent=1))
    views = getattr(k, "views", [(0.75, -1.0, 0.62)])
    for i, v in enumerate(views):
        _preview(sc, parts, out / ("preview_parts.png" if i == 0 else f"preview_parts_{i}.png"), view=v, res=getattr(k, "preview_res", 400), first=(i == 0))
    lo = Vector([min((o.matrix_world @ Vector(c))[i] for o in parts for c in o.bound_box) for i in range(3)])
    hi = Vector([max((o.matrix_world @ Vector(c))[i] for o in parts for c in o.bound_box) for i in range(3)])
    return tris, [round(v, 2) for v in (hi - lo)]

def export_roblox(k, name, out, uv_studs=4.0):
    import json
    out.mkdir(parents=True, exist_ok=True); sc = k.sc
    groups = {}
    for p in k.pieces: groups.setdefault(p.data.materials[0].name.split(".")[0], []).append(p)
    parts, tris = [], 0
    for mat, obs in groups.items():
        for o in bpy.context.view_layer.objects: o.select_set(o in obs)
        bpy.context.view_layer.objects.active = obs[0]
        if len(obs) > 1: bpy.ops.object.join()
        ob = bpy.context.active_object; ob.name = ob.data.name = mat
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.uv.cube_project(cube_size=uv_studs, scale_to_bounds=False, correct_aspect=False)  # material tiles at world scale
        bpy.ops.object.mode_set(mode="OBJECT")
        ob.data.calc_loop_triangles(); tris += len(ob.data.loop_triangles)
        rm, rgb = ROBLOX[mat]
        m = bpy.data.materials.new(mat + "_flat"); m.use_nodes = True                 # preview colour only
        m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*[((c / 255) ** 2.2) for c in rgb], 1)
        m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.55
        pa = getattr(k, "preview_alpha", {}).get(mat)                                   # opt-in, preview only: see-through glass
        if pa is not None:
            m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = pa
            if hasattr(m, "surface_render_method"): m.surface_render_method = "BLENDED"
        if rm == "Neon" and getattr(k, "preview_glow", False):                          # opt-in, preview only: Neon pieces glow
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (*[((c / 255) ** 2.2) for c in rgb], 1)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.5
        ob.data.materials.clear(); ob.data.materials.append(m)
        parts.append(ob); assert len(ob.data.loop_triangles) <= 20000, (name, mat)
    for o in bpy.context.view_layer.objects: o.select_set(o in parts)
    bpy.ops.export_scene.gltf(filepath=str(out / f"{name}_rbx.glb"), export_format="GLB", use_selection=True, export_materials="NONE")
    (out / f"{name}_rbx.json").write_text(json.dumps({p.name: ROBLOX[p.name] for p in parts}))
    _preview(sc, parts, out / "preview_rbx.png")
    lo = Vector([min((o.matrix_world @ Vector(c))[i] for o in parts for c in o.bound_box) for i in range(3)])
    hi = Vector([max((o.matrix_world @ Vector(c))[i] for o in parts for c in o.bound_box) for i in range(3)])
    return tris, [round(v, 2) for v in (hi - lo)]


def _preview(sc, obs, path, view=(0.75, -1.0, 0.62), res=400, first=True):
    bb = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
    lo = Vector([min(v[i] for v in bb) for i in range(3)]); hi = Vector([max(v[i] for v in bb) for i in range(3)])
    ctr, size = (lo + hi) / 2, max((hi - lo).length, 1.0)
    if first:                                                  # ground, camera, sun and world are made once per scene
        bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, min(lo.z, 0.0)))
        gm = bpy.data.materials.new("g"); gm.use_nodes = True
        gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.2, 0.17, 0.14, 1)
        bpy.context.active_object.data.materials.append(gm)
        cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
        sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
        sun.data.energy = 3.5; sun.data.color = (1, 0.9, 0.78); sun.rotation_euler = (math.radians(50), 0, math.radians(35))
        if not sc.world: sc.world = bpy.data.worlds.new("w")
        sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.35, 0.33, 0.32, 1)
    cam = sc.camera
    cam.location = ctr + Vector(view) * size * 1.25; cam.data.lens = 50
    cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = sc.render.resolution_y = res
    sc.render.filepath = str(path); bpy.ops.render.render(write_still=True)


# ---------- bake + export ----------
def _srgb(c):
    c = np.clip(c, 0, 1); return np.where(c <= 0.0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - 0.055)

def write_png(path, a):                      # a: HxWx3|4 uint8, row 0 = top
    ch = a.shape[2]; raw = b"".join(b"\x00" + a[r].tobytes() for r in range(a.shape[0]))
    def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", a.shape[1], a.shape[0], 8, 6 if ch == 4 else 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))

def bake_and_export(k, name, out):
    out.mkdir(parents=True, exist_ok=True); sc = k.sc
    for o in bpy.context.view_layer.objects: o.select_set(o in k.pieces)
    bpy.context.view_layer.objects.active = k.pieces[0]
    bpy.ops.object.join()
    ob = bpy.context.active_object; ob.name = name
    me = ob.data; me.calc_loop_triangles()
    assert len(me.loop_triangles) <= 20000, f"{name}: {len(me.loop_triangles)} tris, over Roblox's 20k per mesh"
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.004)
    bpy.ops.object.mode_set(mode="OBJECT")

    bpy.ops.mesh.primitive_plane_add(size=40); ground = bpy.context.active_object   # contact shading only
    for o in bpy.context.view_layer.objects: o.select_set(o == ob)
    bpy.context.view_layer.objects.active = ob
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"
    sc.world = bpy.data.worlds.new("w"); sc.world.light_settings.distance = 0.9

    def bake(kind, samples, cs):
        img = bpy.data.images.new(kind, TEX, TEX, float_buffer=True); img.colorspace_settings.name = cs
        for m in me.materials:
            n = m.node_tree.nodes.new("ShaderNodeTexImage"); n.image = img; m.node_tree.nodes.active = n
        sc.cycles.samples = samples
        if kind == "DIFFUSE": bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"}, margin=6)
        else: bpy.ops.object.bake(type="AO", margin=6)
        return np.array(img.pixels[:], np.float32).reshape(TEX, TEX, 4)

    col = bake("DIFFUSE", 4, "Linear Rec.709"); ao = bake("AO", 48, "Non-Color")[:, :, :1]
    bpy.data.objects.remove(ground)
    rgb = col[:, :, :3] * (0.4 + 0.6 * ao)
    rgba = np.concatenate([(_srgb(rgb) * 255).round(), np.full((TEX, TEX, 1), 255)], 2).astype(np.uint8)
    png = out / f"{name}_color.png"; write_png(png, rgba[::-1])       # Blender rows bottom-up, PNG top-down

    bmat = bpy.data.materials.new("baked"); bmat.use_nodes = True
    tn = bmat.node_tree.nodes.new("ShaderNodeTexImage"); tn.image = bpy.data.images.load(str(png))
    bs = bmat.node_tree.nodes["Principled BSDF"]; bs.inputs["Roughness"].default_value = 0.75
    bmat.node_tree.links.new(tn.outputs[0], bs.inputs["Base Color"])
    me.materials.clear(); me.materials.append(bmat)
    bpy.ops.export_scene.gltf(filepath=str(out / f"{name}.glb"), export_format="GLB", use_selection=True)

    # preview, framed on the bounding box
    bb = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    lo = Vector([min(v[i] for v in bb) for i in range(3)]); hi = Vector([max(v[i] for v in bb) for i in range(3)])
    ctr, size = (lo + hi) / 2, max((hi - lo).length, 1.0)
    bpy.ops.mesh.primitive_plane_add(size=200)
    gm = bpy.data.materials.new("g"); gm.use_nodes = True
    gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.2, 0.17, 0.14, 1)
    bpy.context.active_object.data.materials.append(gm)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
    cam.location = ctr + Vector((0.75, -1.0, 0.62)) * size * 1.25; cam.data.lens = 50
    cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
    sun.data.energy = 3.5; sun.data.color = (1, 0.9, 0.78); sun.rotation_euler = (math.radians(50), 0, math.radians(35))
    sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.35, 0.33, 0.32, 1)
    sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = sc.render.resolution_y = 400
    sc.render.filepath = str(out / "preview.png"); bpy.ops.render.render(write_still=True)
    return len(me.loop_triangles), [round(v, 2) for v in (hi - lo)]
