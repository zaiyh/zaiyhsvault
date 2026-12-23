"""Build props in one Blender run, then a labelled-free contact sheet of their previews.

    blender -b -P scripts/blender/props/run.py -- library/props crate barrel table

Each name is a module here with make(k). Output: library/props/<name>/ and library/props/_sheet.png.
"""
import bpy, importlib, sys, time
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import kit

args = sys.argv[sys.argv.index("--") + 1:]
rbx = "--roblox" in args                       # Roblox-native: per-material meshes, materials set in Studio
parts = "--parts" in args                      # rigged props: one mesh per moving part and material (kit.export_parts)
args = [a for a in args if a not in ("--roblox", "--parts")]
root, names = Path(args[0]).resolve(), args[1:]
tiles = []
for i, name in enumerate(names):
    t0 = time.time()
    k = kit.Kit(seed=i + 7)
    importlib.import_module(name).make(k)
    tris, size = (kit.export_parts if parts else kit.export_roblox if rbx else kit.bake_and_export)(k, name, root / name)
    print(f"[prop] {name}: {tris} tris, size studs {size}, {time.time() - t0:.0f}s", flush=True)
    im = bpy.data.images.load(str(root / name / ("preview_parts.png" if parts else "preview_rbx.png" if rbx else "preview.png")))
    tiles.append(np.array(im.pixels[:], np.float32).reshape(im.size[1], im.size[0], 4)[::-1, :, :3])

cols = min(4, len(tiles)); rows = -(-len(tiles) // cols); h, w = tiles[0].shape[:2]
sheet = np.full((rows * h, cols * w, 3), 0.1, np.float32)
for i, t in enumerate(tiles):
    r, c = divmod(i, cols); sheet[r * h:(r + 1) * h, c * w:(c + 1) * w] = t
kit.write_png(root / "_sheet.png", (np.clip(sheet, 0, 1) * 255).round().astype(np.uint8))
