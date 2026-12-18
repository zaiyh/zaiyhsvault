"""Fix 'Texture needs to support streaming' validation errors: NeverStream off, mips from texture group, then save."""
from ue import *
import json, sys
OB = "EditorToolset.ObjectToolset"; R = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/"
for p in sys.argv[1:]:
    n = p.split("/")[-1]; o = {"refPath": f"{R}{p}.{n}"}
    before = t(OB, "GetProperties", {"instance": o, "properties": ["NeverStream", "MipGenSettings", "LODGroup"]})[0]
    t(OB, "SetProperties", {"instance": o, "values": json.dumps({"NeverStream": False, "MipGenSettings": "TMGS_FromTextureGroup"})})
    t("EditorToolset.AssetToolset", "SaveAsset", {"assetPath": o["refPath"].split(".")[0]})
    after = t(OB, "GetProperties", {"instance": o, "properties": ["NeverStream", "MipGenSettings"]})[0]
    print(n, "|", str(before)[:160], "->", str(after)[:120], flush=True)
