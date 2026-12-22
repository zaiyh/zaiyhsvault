"""How much of each monster's surface has a bump map facing backwards (blue under half): the bake ray started inside a thin layer
and hit its far side, which shows as grey patches in game. Fix: more triangles and/or a bigger cage in rebake_sharp.py.
blender.exe -b -P bake_check.py -- <steal-tycoon dir> <low name> ...   Clean monsters are under ~1.5%; Plaguebeak was bad at 15k triangles."""
import bpy, sys, glob
import numpy as np
G, *N = sys.argv[sys.argv.index('--') + 1:]
for n in N:
    f = glob.glob(f'{G}/meshy/sharp/{n}/*_Meshy.fbx')[0]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f)
    im = bpy.data.images.load(f[:-4] + '_normal.png'); w, h = im.size; px = np.empty(w * h * im.channels, 'f4'); im.pixels.foreach_get(px); bad = px.reshape(h, w, -1)[..., 2] < .5
    miss = tot = 0.0
    for o in [o for o in bpy.data.objects if o.type == 'MESH']:
        uv = np.empty(len(o.data.loops) * 2, 'f4'); o.data.uv_layers.active.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
        for p in o.data.polygons:
            c = uv[p.loop_start:p.loop_start + p.loop_total]; m = c.mean(0)
            for q in [m] + [(m + k) / 2 for k in c]:
                tot += p.area; miss += p.area * bool(bad[int(q[1] % 1 * h) % h, int(q[0] % 1 * w) % w])
    print('BACKWARDS', n, f'{100 * miss / tot:.1f}%')
