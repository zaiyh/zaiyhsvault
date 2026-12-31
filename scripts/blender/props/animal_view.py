"""An animal model seen through its own shot's camera, without Studio: old and new side by side at the size they really have (Scaredy-Cat detail pass, 2026-12-31).
  blender -b -P scripts/blender/props/animal_view.py -- <out folder> <tag> <view>=<file.blend> [...]     -> <out>/<view>_<tag>.png
The light is only close to Studio's: judge form and size here, light and shine there."""
import sys, bpy, numpy as np; from math import radians as rad, tan, atan, degrees; from pathlib import Path
A = sys.argv[sys.argv.index("--") + 1:]; ROOT = Path(__file__).resolve().parents[3]
v3 = lambda *a: np.array(a, float); T = np.array([[-1, 0, 0], [0, 0, 1], [0, 1, 0]], float)          # Roblox (x, y, z) -> Blender (-x, z, y)
def ang(x, y, z): cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z); return np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
def look(p, l): z = (p - l) / np.linalg.norm(p - l); x = np.cross((0, 1, 0), z); x /= np.linalg.norm(x); return np.c_[x, np.cross(z, x), z]
def mat(p, R, k=1): M = np.eye(4); M[:3, :3] = T @ R @ T.T * k; M[:3, 3] = T @ p; return M.T.ravel()    # row-major for foreach_set
Y = lambda d: ang(0, rad(d), 0); e = 0; shark = Y(-122) @ ang(rad(24), 0, 0); top = v3(-24.6, 5.42, 21.6)
# view: model CFrame (p, R, scale), lens, look, fov, picture size, sun from, extra
VIEW = dict(
  s13=((v3(.4, 1.62, .4), Y(226), 1), v3(1.4, 8.0, 23.2), v3(-.25, 4.7, -1), 46, (540, 960), v3(-.5, 1, .9), "rock"),
  s13face=((v3(.4, 1.62, .4), Y(226), 1), v3(6.4, 5.4, 12), v3(3.1, 3.9, 3.2), 34, (800, 800), v3(-.5, 1, .9), "rock"),
  s64=((v3(.4, 1.62, .4), Y(226), 1), v3(4.4, 5.6, -21), v3(4.2, 4.2, -10.6), 40, (540, 960), v3(-.4, 1, -.6), "rock"),
  s12=((v3(-.6, 6.3, 0), shark, 1), v3(.2, 3.2, 25), v3(-.1, 6.3, 0), 50, (540, 960), v3(.4, 1, .7), ""),
  s12head=((v3(-.6, 6.3, 0), shark, 1), v3(6, 6.5, 14.5), v3(3.4, 8.2, 2.4), 40, (800, 800), v3(.4, 1, .7), ""),
  s63=((v3(-4.4, 11, 2), Y(-122) @ ang(rad(18), 0, 0), 1), v3(.2, 4.4, -42.8), v3(.35, 3.9, -32), 40, (540, 960), v3(.2, 1, -.8), ""),
  s7=((v3(0, 0, 0), Y(100), .92), v3(-1.6, .9, 7.2), v3(.12, .58, 0), 13, (540, 540), v3(.5, 1, .7), ""),
  s8=((v3(0, 0, 0), Y(168), .74), v3(1.6, 1.0, 8.6), v3(0, .0, 0), 17, (540, 540), v3(.5, 1, .7), ""),
  wasp=((v3(0, 0, 0), Y(50), .62), v3(0, 1.2, 4), v3(0, 0, 0), 15, (540, 540), v3(.5, 1, .7), ""),
  dog=((v3(0, 0, 0), Y(116), 1), v3(-1.5, 3.2, 14.4), v3(-.4, 1.9, 0), 24, (720, 720), v3(.5, 1, .8), ""),
  doghead=((v3(0, 0, 0), Y(116), 1), v3(-4.4, 3.2, 8.4), v3(-1.7, 2.7, .8), 24, (720, 720), v3(.5, 1, .8), ""))
def load(f):
    with bpy.data.libraries.load(str(f)) as (a, b): b.objects = a.objects
    L = [o for o in b.objects if o and o.type == "MESH"]
    for o in L: bpy.context.scene.collection.objects.link(o)
    return L
def paint(o, rough):
    for i, m in enumerate(o.data.materials):
        q = bpy.data.materials.new("p"); q.use_nodes = True; n = q.node_tree.nodes; b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = .4; b.inputs["Alpha"].default_value = .55 if m and m.name.startswith("wing") else 1; a = n.new("ShaderNodeAttribute"); a.attribute_name = "Col"; q.node_tree.links.new(a.outputs["Color"], b.inputs["Base Color"]); o.data.materials[i] = q
    if "Nrm" in o.data.attributes: k = np.empty(len(o.data.vertices) * 3, "f4"); o.data.attributes["Nrm"].data.foreach_get("vector", k); o.data.normals_split_custom_set_from_vertices(k.reshape(-1, 3).tolist())
def box(p, R, size, col):
    c = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)]) * size; me = bpy.data.meshes.new("b"); me.from_pydata(((T @ (R @ c.T + p[:, None])).T).tolist(), [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); me.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", [*col, 1] * 8); me.materials.append(None); o = bpy.data.objects.new("b", me); bpy.context.scene.collection.objects.link(o); paint(o, .6)
out, tag = Path(A[0]), A[1]; out.mkdir(parents=True, exist_ok=True)
for job in A[2:]:
    n, f = job.split("="); (p, R, k), eye, at, fov, res, sun, extra = VIEW[n]; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
    from mathutils import Matrix; M4 = lambda p, R, k=1: Matrix([list(r) for r in mat(p, R, k).reshape(4, 4).T])
    for o in load(Path(f).resolve()): paint(o, .45); o.matrix_world = M4(p, R, k)
    if extra == "rock":
        for o in load(ROOT / "library/props/zoo_rock/rock.blend"): paint(o, .8); o.matrix_world = M4(v3(0, -1.2, 0), np.eye(3), 1.15)
        H = v3(.86, .22, .44); H /= np.linalg.norm(H); X = np.cross(H, (0, 1, 0)); X /= np.linalg.norm(X); B = np.c_[X, H, np.cross(X, H)]; c = v3(-.1, 6.75, .1)            # the sleeping boy as blocks: he must still lie on it
        for off, size, col in (((0, 0, 0), (2, 2, 1), (.7, .5, .05)), ((0, 1.6, 0), (1.2, 1.2, 1.2), (.75, .5, .35)), ((.5, -2, 0), (1, 2, 1), (.1, .2, .45)), ((-.5, -2, 0), (1, 2, 1), (.1, .2, .45))): box(c + B @ v3(*off), B, size, col)
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); S.collection.objects.link(cam); S.camera = cam; cam.data.sensor_fit = "VERTICAL"; cam.data.angle = rad(fov); cam.matrix_world = M4(eye, look(eye, at)) @ Matrix.Rotation(0, 4, "X")
    Rb = T @ look(eye, at); cam.matrix_world = Matrix([[*Rb[i], (T @ eye)[i]] for i in range(3)] + [[0, 0, 0, 1]])
    l = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); S.collection.objects.link(l); l.data.energy = 3.4; l.data.angle = .02; l.data.color = (1, .95, .86); d = T @ sun; l.rotation_euler = __import__("mathutils").Vector(d.tolist()).to_track_quat("Z", "Y").to_euler()
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.42, .56, .72, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .75
    S.render.engine = "CYCLES"; P = bpy.context.preferences.addons["cycles"].preferences; P.compute_device_type = "OPTIX"; P.get_devices(); [setattr(x, "use", True) for x in P.devices]; S.cycles.device = "GPU"; S.cycles.samples = 40; S.cycles.use_denoising = False; S.cycles.max_bounces = 3
    S.view_settings.view_transform = "Standard"; S.render.film_transparent = True; S.render.resolution_x, S.render.resolution_y = res; S.render.filepath = str(out / f"{n}_{tag}.png"); bpy.ops.render.render(write_still=True); print("[view]", n, tag, flush=True)
