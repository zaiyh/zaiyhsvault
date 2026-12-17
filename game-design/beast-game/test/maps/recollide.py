"""Re-import the ground + indoor kit meshes with their UCX collision boxes; keeps the existing materials and textures."""
import json
from ue import *
SM = "EditorToolset.StaticMeshToolset"; RT = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e"
BL = "C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/"
items = [("Ground", f"SM_Ground_{k}", "out_ground") for k in ("grass", "dirt", "snow", "asphalt", "concrete")] + \
        [("Indoor", f"SM_In_{th}_{p}", "out_indoor") for th in ("mansion", "hospital", "ward") for p in ("Wall", "Door", "Floor")]
for folder, n, src in items:
    m = {"refPath": f"{RT}/{folder}/{n}.{n}"}
    mats = {s: t(SM, "GetMaterial", {"mesh": m, "slotName": s})[0] for s in t(SM, "GetMaterialSlots", {"mesh": m})[0]}
    t(SM, "ImportFile", {"folderPath": f"{RT}/{folder}", "assetName": n, "sourceFile": BL + f"{src}/{n}.fbx", "bImportMaterials": False, "bImportTextures": False,
                         "bCombineMeshes": True, "bReplaceExisting": True, "bSave": True, "bImportCollision": True})
    t(SM, "SetCollisionComplexity", {"mesh": m, "complexity": "CTF_UseDefault"})
    for s, mt in mats.items():
        try: t(SM, "SetMaterial", {"mesh": m, "slotName": s, "material": mt if isinstance(mt, dict) else {"refPath": mt}})
        except Exception as e: print("mat", n, s, str(e)[:120])
    t("EditorToolset.AssetToolset", "SaveAsset", {"assetPath": f"{RT}/{folder}/{n}"})
    print(n, t(SM, "GetCollisionComplexity", {"mesh": m})[0], t(SM, "GetMaterialSlots", {"mesh": m})[0], flush=True)
