"""Re-import the hospital wall + door (tile wainscot, rail, stained paint; blender/indoor_kit.py) with their new materials and UCX collision."""
from ue import *
SM = "EditorToolset.StaticMeshToolset"; RT = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e"
BL = "C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out_indoor/"
for n in ("SM_In_hospital_Wall", "SM_In_hospital_Door"):
    m = {"refPath": f"{RT}/Indoor/{n}.{n}"}
    t(SM, "ImportFile", {"folderPath": f"{RT}/Indoor", "assetName": n, "sourceFile": BL + n + ".fbx", "bImportMaterials": True, "bImportTextures": True,
                         "bCombineMeshes": True, "bReplaceExisting": True, "bSave": True, "bImportCollision": True})
    t(SM, "SetCollisionComplexity", {"mesh": m, "complexity": "CTF_UseDefault"})
    t("EditorToolset.AssetToolset", "SaveAsset", {"assetPath": f"{RT}/Indoor/{n}"})
    print(n, t(SM, "GetMaterialSlots", {"mesh": m})[0], t(SM, "GetCollisionComplexity", {"mesh": m})[0], flush=True)
