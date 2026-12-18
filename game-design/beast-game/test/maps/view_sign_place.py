"""Import SM_ViewSign (blender/view_sign.py) and stand it over the lobby FIRST PERSON button (ViewButton, view_devices.py). Safe to rerun."""
import sys
from ue import *
from PIL import Image
SM = "EditorToolset.StaticMeshToolset"; RT = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e"
SRC = "C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out_signs/"
if "noimport" not in sys.argv:
    t(SM, "ImportFile", {"folderPath": f"{RT}/Station", "assetName": "SM_ViewSign", "sourceFile": SRC + "SM_ViewSign.fbx", "bImportMaterials": True, "bImportTextures": True,
                         "bCombineMeshes": True, "bReplaceExisting": True, "bSave": True, "bImportCollision": False})
for a in t(LEVEL, "FindActors", {"filter": {"name": "ViewSign"}})[0]:
    p = a["actorPath"]; t(LEVEL, "RemoveFromScene", {"actor": p if isinstance(p, dict) else {"refPath": p}})
BX, BY, BZ, YAW = -7924, 1536, 200, 180                                  # the button (view_devices.py)
UP = float(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] != "noimport" else 120
a, _ = t(LEVEL, "AddToSceneFromAsset", {"assetPath": f"{RT}/Station/SM_ViewSign.SM_ViewSign", "name": "ViewSign", "xform": xf(BX, BY, BZ + UP, YAW)})
t(ACTOR, "SetLabel", {"actor": a, "label": "ViewSign"}); t(LEVEL, "SaveActor", {"actor": a})
tr = [{"translation": {"x": BX + dx, "y": BY + dy, "z": BZ + 120}, "rotation": {"pitch": -5, "yaw": yw, "roll": 0}, "scale3D": {"x": 1, "y": 1, "z": 1}} for dx, dy, yw in ((-700, 0, 0), (700, 0, 180), (0, 700, -90))]
_, im = t(RENDER, "RenderLevelPOVs", {"transforms": tr, "render": {"resolution": 400, "fOV": 70}})
s = Image.new("RGB", (1200, 400)); [s.paste(i.resize((400, 400)), (400 * k, 0)) for k, i in enumerate(im)]; s.save("view_sign.jpg", quality=80); print("placed", UP)
