"""Import the Blender furniture (blender/furniture_kit.py -> out_furn) into /Furniture with materials, textures and UCX collision."""
import glob, json, os, sys
from ue import *
SM = "EditorToolset.StaticMeshToolset"; RT = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e"
BL = "C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out_furn/"
names = sys.argv[1:] or [os.path.basename(f)[:-4] for f in glob.glob(BL + "SM_F_*.fbx")]
for n in names:
    m = {"refPath": f"{RT}/Furniture/{n}.{n}"}
    t(SM, "ImportFile", {"folderPath": f"{RT}/Furniture", "assetName": n, "sourceFile": BL + n + ".fbx", "bImportMaterials": True, "bImportTextures": True,
                         "bCombineMeshes": True, "bReplaceExisting": True, "bSave": True, "bImportCollision": True})
    t(SM, "SetCollisionComplexity", {"mesh": m, "complexity": "CTF_UseDefault"})
    t("EditorToolset.AssetToolset", "SaveAsset", {"assetPath": f"{RT}/Furniture/{n}"})
    print(n, t(SM, "GetMaterialSlots", {"mesh": m})[0], flush=True)
# The FBX brings its textures in from .fbm folders at odd sizes (1024x1026, 1024x985) -> NoMipmaps -> Launch Session fails
# with "Texture needs to support streaming". Always put the 1024x1024 blender/furniture_tex versions back over them, streaming on.
import runpy; runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fix_tex_pow2.py"))
