# Crowned trait: a cartoon gold crown (band + 5 points with ball tips + red gems), feet at z=0, ~44 cm wide.
# blender.exe -b -P crown.py -- <out_dir>   -> <out_dir>/SM_Crown.fbx (materials "Gold", "Gem") + preview.png
import bpy, math, os, sys
OUT = sys.argv[sys.argv.index('--') + 1]
os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name, col):
    m = bpy.data.materials.new(name); m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*col, 1)
    m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 0.8 if name == 'Gold' else 0.0
    return m
gold, gem = mat('Gold', (1.0, 0.68, 0.12)), mat('Gem', (0.9, 0.05, 0.08))
parts = []
def add(o, m):
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); parts.append(o)

R, H = 0.20, 0.10                                    # band radius / height (metres)
bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=0.03, major_segments=48, minor_segments=12, location=(0, 0, H / 2))
band = bpy.context.active_object; band.scale.z = H / 0.06; add(band, gold)
for z in (0.0, H):                                   # rims
    bpy.ops.mesh.primitive_torus_add(major_radius=R + 0.005, minor_radius=0.016, location=(0, 0, z)); add(bpy.context.active_object, gold)
for i in range(5):
    a = i / 5 * math.tau
    x, y = math.cos(a) * R, math.sin(a) * R
    bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=0.06, radius2=0.0, depth=0.15, location=(x * 1.04, y * 1.04, H + 0.065))
    c = bpy.context.active_object; c.rotation_euler = (-math.sin(a) * math.radians(12), math.cos(a) * math.radians(12), 0); add(c, gold)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.03, location=(x * 1.1, y * 1.1, H + 0.15)); add(bpy.context.active_object, gold)
    b = a + math.tau / 10                            # gems between the points, on the band
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.03, location=(math.cos(b) * (R + 0.03), math.sin(b) * (R + 0.03), H / 2))
    add(bpy.context.active_object, gem)
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.join()
crown = bpy.context.active_object; crown.name = 'SM_Crown'
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, 'SM_Crown.fbx'), use_selection=True, apply_unit_scale=True, mesh_smooth_type='FACE')

S = bpy.context.scene
bpy.ops.object.light_add(type='SUN', rotation=(0.8, 0.2, 0.6)); S.objects[-1].data.energy = 4
bpy.ops.object.camera_add(location=(0.9, -0.9, 0.55), rotation=(math.radians(75), 0, math.radians(45))); S.camera = bpy.context.active_object
S.render.engine = 'BLENDER_EEVEE'; S.render.resolution_x = S.render.resolution_y = 400; S.render.film_transparent = True
S.render.filepath = os.path.join(OUT, 'preview.png'); bpy.ops.render.render(write_still=True)
d = crown.dimensions; print('CROWN', round(d.x, 3), round(d.y, 3), round(d.z, 3), len(crown.data.polygons))
