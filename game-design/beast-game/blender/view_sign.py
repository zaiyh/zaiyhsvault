# FIRST PERSON sign over the lobby view button (2026-12-18), same wood/aged style as signs_art.py + signs_mesh.py.
# python view_sign.py <abs out_signs>  (art), then blender -b -P view_sign.py -- <abs out_signs>  (mesh). Pivot = arrow tip, front +X.
import os, sys
if "bpy" not in sys.modules and not any("blender" in a.lower() for a in sys.argv[:1]):
    try: import bpy
    except ImportError: bpy = None
else: import bpy
if bpy is None:
    sys.argv = [sys.argv[0], sys.argv[1]]; OUT = sys.argv[1]
    import numpy as np
    from PIL import Image, ImageDraw
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "signs_art.py"), encoding="utf-8").read().split("W,H,PH=")[0])   # helpers only
    im = Image.new("RGB", (1024, 1024), (20, 40, 70)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 1024, 440), fill=(16, 34, 62)); d.rectangle((18, 18, 1006, 422), outline=GOLD, width=14)
    ctext(d, 512, 170, "FIRST PERSON", fit("FIRST PERSON", imp, 200, 900), (255, 226, 150), 7); ctext(d, 512, 330, "PRESS TO SWITCH VIEW", fit("PRESS TO SWITCH VIEW", body, 70, 860), CREAM, 4)
    d.rectangle((0, 440, 1024, 800), fill=(226, 170, 40)); im = age(im, .6); im.paste(wood(1024, 224), (0, 800)); im.save(f"{OUT}/T_View.png"); print("art ok")
else:
    OUT = sys.argv[sys.argv.index("--") + 1]; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "signs_mesh.py"), encoding="utf-8").read()
    exec(src.split("def sign(bm,uv):")[0].replace("OUT=sys.argv[sys.argv.index(\"--\")+1]", "OUT=OUT"))
    def view(bm, uv):                                    # board + posts above, arrow pointing down at the button; z 0 = arrow tip
        ws = 224 / 1024; zb = .62
        for y in (-1.12, 1.12): box(bm, uv, -0.06, 0.06, y - 0.06, y + 0.06, zb - .05, zb + 1.05, None, ws)
        box(bm, uv, -0.05, 0.05, -1.04, 1.04, zb, zb + .9, (0, 1 - 440 / 1024, 1, 1), ws); box(bm, uv, -0.12, 0.12, -1.25, 1.25, zb + .9, zb + 1.0, None, ws)
        P = [(-0.14, zb), (0.14, zb), (0.14, .32), (0.32, .32), (0, 0), (-0.32, .32), (-0.14, .32)]
        F = [bm.verts.new((0.05, y, z)) for y, z in P]; B = [bm.verts.new((-0.05, y, z)) for y, z in P]
        for vs in (F[::-1], B, *[[F[i], F[(i + 1) % 7], B[(i + 1) % 7], B[i]] for i in range(7)]):
            f = bm.faces.new(vs)
            for l in f.loops: l[uv].uv = (0.3 + 0.4 * (l.vert.co.y + 0.4), 0.45 + 0.1 * l.vert.co.z)
    o = build("SM_ViewSign", "T_View.png", view, 0.12); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, "SM_ViewSign.fbx"), use_selection=True, apply_unit_scale=True, apply_scale_options="FBX_SCALE_UNITS", axis_forward="X", axis_up="Z", bake_space_transform=True, object_types={"MESH"}, mesh_smooth_type="FACE", add_leaf_bones=False, path_mode="COPY", embed_textures=True)
    print("EXPORTED", [round(v, 2) for v in o.dimensions])
