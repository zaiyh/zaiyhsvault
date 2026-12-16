import json, sys
from ue import *
SRC="C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out_signs/"
ROOT="/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Station"
SM="EditorToolset.StaticMeshToolset"
for n in ("SM_Start","SM_Sign_Easy","SM_Sign_Medium","SM_Sign_Hard","SM_Sign_Board","SM_Sign_Rules","SM_TrophyWall"):
    r=t(SM,"ImportFile",{"folderPath":ROOT,"assetName":n,"sourceFile":SRC+n+".fbx","bImportMaterials":True,"bImportTextures":True,"bCombineMeshes":True,"bReplaceExisting":True,"bSave":True,"bImportCollision":True})[0]; print(n,str(r)[:200],flush=True)
m={"refPath":f"{ROOT}/SM_Sign_Easy.SM_Sign_Easy"}
print("bounds",t(SM,"GetBounds",{"mesh":m})[0]); print("slots",t(SM,"GetMaterialSlots",{"mesh":m})[0])
