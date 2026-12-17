"""import blender/out_indoor SM_In_<theme>_{Wall,Door,Floor}.fbx (indoor kit, CC0 photo textures) into /Indoor; collide with the real mesh."""
import json
from ue import *
SRC="C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/out_indoor/"
ROOT="/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Indoor"; SM="EditorToolset.StaticMeshToolset"; OB="EditorToolset.ObjectToolset"
for th in ("mansion","hospital","ward"):
    for p in ("Wall","Door","Floor"):
        n=f"SM_In_{th}_{p}"; r=t(SM,"ImportFile",{"folderPath":ROOT,"assetName":n,"sourceFile":SRC+n+".fbx","bImportMaterials":True,"bImportTextures":True,"bCombineMeshes":True,"bReplaceExisting":True,"bSave":True,"bImportCollision":False})[0]
        m={"refPath":f"{ROOT}/{n}.{n}"}; t(SM,"SetCollisionComplexity",{"mesh":m,"complexity":"CTF_UseComplexAsSimple"})
        print(n,t(SM,"GetBounds",{"mesh":m})[0],t(SM,"GetMaterialSlots",{"mesh":m})[0],flush=True)
TX=[a for a in t("EditorToolset.AssetToolset","ListAssets",{"path":ROOT})[0] if "_diff" in str(a) or "_nor" in str(a) or "_rough" in str(a)] if False else []
