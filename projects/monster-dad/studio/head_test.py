"""blender -b -P projects/monster-dad/studio/head_test.py -- <mo_suit_head|mo_real_head>  : builds one head, exports it for Studio, renders front and 3/4 to out/monster-dad/look."""
import bpy, sys, math
from pathlib import Path
V = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(V / "scripts/blender/props"))
import kit, importlib
name = sys.argv[-1]; k = kit.Kit(7); importlib.import_module(name).make(k)
t, size = kit.export_roblox(k, name, V / "library/props" / name); print("[head]", name, t, "tris", size)
s = k.sc; c = s.camera; s.view_settings.view_transform = "Standard"
sun = bpy.data.objects["sun"]; sun.data.energy = 2.6; sun.rotation_euler = (math.radians(48), 0, math.radians(-28)); sun.data.color = (1, .95, .88)
s.world.node_tree.nodes["Background"].inputs[0].default_value = (.62, .74, .9, 1); s.world.node_tree.nodes["Background"].inputs[1].default_value = .75
s.render.resolution_x = 640; s.render.resolution_y = 720
from mathutils import Vector
for tag, p in (("front", (0, -11, 1.9)), ("side", (6.6, -8.6, 2.6))):
    c.location = p; c.data.lens = 62; c.rotation_euler = (Vector((0, 0, 1.85)) - c.location).to_track_quat("-Z", "Y").to_euler()
    s.render.filepath = str(V / f"out/monster-dad/look/{name}_{tag}.png"); bpy.ops.render.render(write_still=True)
