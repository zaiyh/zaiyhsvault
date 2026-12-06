# Blender look test: Blaze close-up in the forest with the purple storm behind (final-circle, shot 7).
# Run: python3 lab/blender/blaze_test.py <out.png> [cycles|eevee] [samples]
import sys, math, bpy

out = sys.argv[1]
engine = sys.argv[2] if len(sys.argv) > 2 else "cycles"
samples = int(sys.argv[3]) if len(sys.argv) > 3 else 64

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def hexc(h, a=1.0):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [a]

_mats = {}
def mat(color, rough=0.85, metal=0.0, emit=0.0):
    k = (color, rough, metal, emit)
    if k in _mats: return _mats[k]
    m = bpy.data.materials.new(color); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexc(color)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = hexc(color); b.inputs["Emission Strength"].default_value = emit
    _mats[k] = m; return m

def box(name, size, loc, color, bevel=0.06, rot=(0, 0, 0), **kw):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = o.modifiers.new("bevel", "BEVEL"); mod.width = bevel; mod.segments = 3
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat(color, **kw)); return o

# ---- Blaze (gold skin, ponytail, sweater, satchel) ----
gold, sweater, sleeve, legs = "#f2c448", "#c98f1e", "#b98218", "#b07a16"
G = dict(rough=0.35, metal=0.25)  # "gloss": 0.7 in cast.json
box("legL", (0.95, 1, 2), (-0.5, 0, 1), legs)
box("legR", (0.95, 1, 2), (0.5, 0, 1), legs)
box("torso", (2, 1, 2), (0, 0, 3), sweater, bevel=0.08)
box("armL", (1, 1, 2), (-1.5, 0, 3), gold, **G)
box("armR", (1, 1, 2), (1.55, -0.2, 3.6), gold, rot=(0.0, -0.9, 0), **G)  # pointing up
box("sleeveL", (1.02, 1.02, 0.65), (-1.5, 0, 3.7), sleeve)
box("head", (1.2, 1.2, 1.2), (0, 0, 4.62), gold, bevel=0.22, **G)
box("hair", (1.28, 1.28, 0.45), (0, 0.04, 5.08), "#d9a12a", bevel=0.15)
box("pony", (0.35, 0.5, 0.9), (0, 0.75, 4.75), "#d9a12a", bevel=0.12)
box("strap", (2.05, 1.05, 0.14), (0, 0, 3), "#8e6212", bevel=0.02, rot=(0, 0.8, 0))
box("satchel", (0.55, 0.3, 0.5), (0.75, -0.6, 2.25), "#8e6212", bevel=0.05)
# face: smug closed eyes + smirk, thin dark slabs on the front
for x in (-0.25, 0.25):
    box("eye", (0.24, 0.02, 0.04), (x, -0.61, 4.72), "#2a1c08", bevel=0)
box("smirk", (0.3, 0.02, 0.04), (0.1, -0.61, 4.38), "#2a1c08", bevel=0, rot=(0, 0.25, 0))
for x in (-0.3, 0.3):
    box("brow", (0.3, 0.02, 0.07), (x, -0.61, 4.92), "#8a5a10", bevel=0, rot=(0, -0.15 if x < 0 else 0.15, 0))

# ---- ground, trees, rocks ----
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0)); bpy.context.object.data.materials.append(mat("#5f9a3a"))
box("path", (6, 400, 0.05), (2, 0, 0.02), "#9a7a52", bevel=0)
import random; random.seed(4)
for i in range(40):
    x = random.uniform(-40, 40); y = random.uniform(6, 80)
    if abs(x - 2) < 5: continue
    h = random.uniform(5, 9)
    box("trunk", (1.2, 1.2, h), (x, y, h / 2), "#6a4628", bevel=0.1)
    box("leaves", (5, 5, 3.5), (x, y, h + 1.2), random.choice(["#3f7f2e", "#356f28", "#4a8a34"]), bevel=0.3)
for i in range(15):
    box("rock", (random.uniform(0.6, 1.6),) * 3, (random.uniform(-15, 15), random.uniform(3, 25), 0.3), "#8a8a90", bevel=0.2)
box("crate", (1.4, 1.4, 1.4), (-3.5, 4, 0.7), "#a87a3a", bevel=0.05)

# ---- the storm: purple glowing wall + purple fog ----
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 55, 20), rotation=(math.radians(90), 0, 0)); bpy.context.object.scale = (200, 60, 1)
wall = bpy.context.object
sm = bpy.data.materials.new("storm"); sm.use_nodes = True; nt = sm.node_tree
nt.nodes.clear()
o = nt.nodes.new("ShaderNodeOutputMaterial")
mix = nt.nodes.new("ShaderNodeMixShader"); tr = nt.nodes.new("ShaderNodeBsdfTransparent")
em = nt.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = hexc("#8a4dff"); em.inputs[1].default_value = 2.5
mix.inputs[0].default_value = 0.8
nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], o.inputs[0])
sm.blend_method = "BLEND" if hasattr(sm, "blend_method") else None
wall.data.materials.append(sm)

# ---- sky + sun ----
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]
sky = w.node_tree.nodes.new("ShaderNodeTexSky")
try: sky.sky_type = "NISHITA"; sky.sun_elevation = math.radians(35); sky.sun_rotation = math.radians(200)
except Exception: pass
w.node_tree.links.new(sky.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 0.12
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), 0, math.radians(-35)))
sun = bpy.context.object.data; sun.energy = 3.0; sun.angle = math.radians(4); sun.color = (1, 0.93, 0.8)
# purple rim light from the storm side + warm key fill on the face
bpy.ops.object.light_add(type="AREA", location=(2.5, 4, 6)); r = bpy.context.object
r.data.energy = 900; r.data.color = (0.6, 0.35, 1); r.data.size = 4
r.rotation_euler = (math.radians(-120), 0, math.radians(20))
bpy.ops.object.light_add(type="AREA", location=(-3, -6, 5.5)); f = bpy.context.object
f.data.energy = 250; f.data.size = 3; f.rotation_euler = (math.radians(60), 0, math.radians(-25))

# ---- camera: close-up like shot 7, shallow focus ----
bpy.ops.object.camera_add(location=(-1.2, -7.5, 4.7), rotation=(math.radians(88), 0, math.radians(-8)))
cam = bpy.context.object; sc.camera = cam
cam.data.lens = 50; cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 7.4; cam.data.dof.aperture_fstop = 2.0

sc.render.resolution_x, sc.render.resolution_y = 720, 960
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
if engine == "cycles":
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = samples
    sc.cycles.use_denoising = True; sc.cycles.max_bounces = 4
else:
    sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
    sc.eevee.taa_render_samples = samples
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print("rendered", engine, out)
