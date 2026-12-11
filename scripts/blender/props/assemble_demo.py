"""Snap house-kit pieces (and props) from the library into one cottage and render it: proof the kit fits.

    blender -b -P scripts/blender/props/assemble_demo.py -- library out/house_demo.png

The same transforms are how the pieces go together in Studio (Blender Z up = Studio Y up).
"""
import bpy, math, sys
from mathutils import Matrix, Vector
from pathlib import Path

lib, png = Path(sys.argv[-2]).resolve(), Path(sys.argv[-1]).resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def T(x, y, z): return Matrix.Translation((x, y, z))
def R(a, d): return Matrix.Rotation(math.radians(d), 4, a)

def put(path, M):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(lib / path))
    for o in set(bpy.data.objects) - before:
        if o.parent is None: o.matrix_world = M @ o.matrix_world

put("houses/wall_door/wall_door.glb", T(0, -5, 0))
put("houses/wall_plain/wall_plain.glb", T(0, 5, 0) @ R("Z", 180))
put("houses/wall_window/wall_window.glb", T(-5, 0, 0) @ R("Z", -90))
put("houses/wall_window/wall_window.glb", T(5, 0, 0) @ R("Z", 90))
put("houses/gable/gable.glb", T(0, -5, 10))
put("houses/gable/gable.glb", T(0, 5, 10) @ R("Z", 180))
put("houses/roof_panel/roof_panel.glb", T(0, 0, 15.3) @ R("Z", 90) @ R("X", 45))
put("houses/roof_panel/roof_panel.glb", T(0, 0, 15.3) @ R("Z", -90) @ R("X", 45))
put("houses/door/door.glb", T(-2.15, -5, 0.5) @ R("Z", -25))
put("props/lantern/lantern.glb", T(3.2, -5.8, 6.2))
put("props/barrel/barrel.glb", T(-5.6, -7.2, 0))
put("props/crate/crate.glb", T(4.8, -7.6, 0) @ R("Z", 15))
put("props/crate/crate.glb", T(4.6, -7.4, 2.7) @ R("Z", -10))
put("props/wheelbarrow/wheelbarrow.glb", T(-1.5, -12.5, 0) @ R("Z", 70))

bpy.ops.mesh.primitive_plane_add(size=300)
gm = bpy.data.materials.new("g"); gm.use_nodes = True
gm.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.13, 0.1, 0.08, 1)
bpy.context.active_object.data.materials.append(gm)
lamp = bpy.data.objects.new("l", bpy.data.lights.new("l", "POINT")); sc.collection.objects.link(lamp)
lamp.location = (3.2, -6.3, 6.6); lamp.data.energy = 600; lamp.data.color = (1, 0.75, 0.45)
sun = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); sc.collection.objects.link(sun)
sun.data.energy = 2.2; sun.data.color = (0.85, 0.9, 1.0); sun.rotation_euler = (math.radians(55), 0, math.radians(-30))
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (17, -27, 11); cam.data.lens = 40
cam.rotation_euler = (Vector((0, -2, 5.5)) - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True
sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.2, 0.19, 0.2, 1)
sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x, sc.render.resolution_y = 1000, 760
sc.render.filepath = str(png); bpy.ops.render.render(write_still=True)
