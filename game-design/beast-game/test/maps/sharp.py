"""Full-size textures: LODBias 0 everywhere; signs, trophy wall and HUD art in the UI group, never streamed (performance mode keeps them sharp)."""
from ue import *
import json
OB = "EditorToolset.ObjectToolset"; R = "/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/"
for l in open(__file__.replace("sharp.py", "texlist.txt")):
    p = l.strip(); n = p.split("/")[-1]; o = {"refPath": f"{R}{p}.{n}"}
    ui = p.startswith("Station/") or p.startswith("HudArt/")
    props = {"LODBias": 0}
    if ui: props.update(LODGroup="TEXTUREGROUP_UI", NeverStream=True, MipGenSettings="TMGS_SimpleAverage")
    t(OB, "SetProperties", {"instance": o, "values": json.dumps(props)})
    try: t("EditorToolset.AssetToolset", "SaveAsset", {"assetPath": o["refPath"].split(".")[0]})
    except Exception as e: print("save?", n, str(e)[:120])
    print(n, t(OB, "GetProperties", {"instance": o, "properties": ["LODGroup", "LODBias", "NeverStream"]})[0], flush=True)
