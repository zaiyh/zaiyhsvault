"""import blender/out_ground SM_Ground_<type>.fbx (CC0 photo ground) into /Ground; full-res textures, flat collision."""
import json
from ue import *
SRC="C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out_ground/"
ROOT="/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Ground"; SM="EditorToolset.StaticMeshToolset"; OB="EditorToolset.ObjectToolset"
for k in ("grass","dirt","snow","asphalt","concrete"):
    n=f"SM_Ground_{k}"; r=t(SM,"ImportFile",{"folderPath":ROOT,"assetName":n,"sourceFile":SRC+n+".fbx","bImportMaterials":True,"bImportTextures":True,"bCombineMeshes":True,"bReplaceExisting":True,"bSave":True,"bImportCollision":False})[0]
    m={"refPath":f"{ROOT}/{n}.{n}"}; t(SM,"SetCollisionComplexity",{"mesh":m,"complexity":"CTF_UseComplexAsSimple"})
    print(n,[x["refPath"].split("/")[-1] for x in r] if isinstance(r,list) else str(r)[:300],t(SM,"GetBounds",{"mesh":m})[0],t(SM,"GetMaterialSlots",{"mesh":m})[0],flush=True)
