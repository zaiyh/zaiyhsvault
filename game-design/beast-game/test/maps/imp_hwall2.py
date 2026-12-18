"""Fallback for imp_hwall.py: a re-import over an existing mesh left the new slots on WorldGridMaterial. Import the wall once under a
throwaway name so the materials + textures get created, then point the real wall/door slots at them."""
from ue import *
SM = "EditorToolset.StaticMeshToolset"; RT = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e"; R = f"{RT}/Indoor/"
BL = "C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out_indoor/"
t(SM, "ImportFile", {"folderPath": f"{RT}/IndoorMats", "assetName": "SM_In_hospital_MatTmp", "sourceFile": BL + "SM_In_hospital_Wall.fbx", "bImportMaterials": True,
                     "bImportTextures": True, "bCombineMeshes": True, "bReplaceExisting": True, "bSave": True, "bImportCollision": False})
tmp = {"refPath": f"{RT}/IndoorMats/SM_In_hospital_MatTmp.SM_In_hospital_MatTmp"}   # own folder: the FBX also makes an EntityPrefab named like its object
mats = {s: t(SM, "GetMaterial", {"mesh": tmp, "slotName": s})[0] for s in t(SM, "GetMaterialSlots", {"mesh": tmp})[0]}
print("tmp", mats, flush=True)
for n in ("SM_In_hospital_Wall", "SM_In_hospital_Door"):
    m = {"refPath": f"{R}{n}.{n}"}
    for s, mt in mats.items():
        if "WorldGrid" not in str(mt): t(SM, "SetMaterial", {"mesh": m, "slotName": s, "material": mt})
    t("EditorToolset.AssetToolset", "SaveAsset", {"assetPath": f"{RT}/Indoor/{n}"})
    print(n, [str(t(SM, "GetMaterial", {"mesh": m, "slotName": s})[0])[-40:] for s in t(SM, "GetMaterialSlots", {"mesh": m})[0]], flush=True)
