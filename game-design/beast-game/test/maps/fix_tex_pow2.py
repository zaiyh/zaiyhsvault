"""UEFN validation (2026-12-18 'Unable to play: Validation failed'): every texture needs power-of-2 sides. Re-import the furniture
textures (now all 1024x1024 from furniture_tex.py) over the existing assets, keep normal/rough as linear data, then list any
texture in /Furniture, /IndoorMats, /Station that is still not a power of 2."""
import glob, json, os
from ue import *
TX = "EditorToolset.TextureToolset"; OB = "EditorToolset.ObjectToolset"; RT = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e"
FT = "C:/Users/isaia/Downloads/roblox short soundtrack/blocky-3d-story-video/zaiyhsvault/game-design/beast-game/blender/furniture_tex/"
# The FBX import wires *_rough into FBXLegacyPhongSurfaceMaterial's ShininessMap: shininess is the OPPOSITE of roughness, so rust
# and rubber came out glossy, mirroring the sky in blue streaks (2026-12-18). UEFN gets an inverted copy of every roughness map.
from PIL import Image, ImageOps
GL = FT.rstrip("/") + "_gloss/"; os.makedirs(GL, exist_ok=True)
for f in glob.glob(FT + "*_rough.jpg"): ImageOps.invert(Image.open(f).convert("L")).save(GL + os.path.basename(f), quality=92)
for f in sorted(glob.glob(FT + "*.jpg")):
    n = os.path.basename(f)[:-4]; ref = {"refPath": f"{RT}/Furniture/{n}.{n}"}
    if n.endswith("_rough"): f = GL + os.path.basename(f)
    try: t(TX, "GetSize", {"texture": ref})
    except Exception: print("not in UEFN, skip", n); continue
    t(TX, "ImportFile", {"folderPath": f"{RT}/Furniture", "assetName": n, "sourceFile": f, "bReplaceExisting": True, "bSave": False})
    props = {"SRGB": False, "CompressionSettings": "TC_Normalmap" if n.endswith("_nor") else "TC_Masks"} if not n.endswith("_diff") else {}
    # streaming on (2026-12-18 Launch Session: "Texture needs to support streaming" on linen/velvet/stained_nor)
    props.update(NeverStream=False, MipGenSettings="TMGS_FromTextureGroup", PowerOfTwoMode="StretchToPowerOfTwo")
    t(OB, "SetProperties", {"instance": ref, "values": json.dumps(props)})
    t("EditorToolset.AssetToolset", "SaveAsset", {"assetPath": f"{RT}/Furniture/{n}"})
    s = t(TX, "GetSize", {"texture": ref})[0]; print(n, s["x"], s["y"], flush=True)
