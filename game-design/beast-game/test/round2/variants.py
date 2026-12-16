import re, json
from ue import *
ok=lambda p: t("EditorToolset.AssetToolset","Exists",{"path":p.split(".")[0]})[0]
R=[l.rstrip("\n").split("|") for l in open("rrails.txt",encoding="utf-8")]
for s in ("GrandStation_Floor_A_B","GrandStation_Floor_C_E","GrandStation_Wall_B_A","GrandStation_Wall_B_Window_A","GrandStation_Wall_B_Window_B","GrandStation_Roof_A_A","GrandStation_Roof_A_B","GrandStation_Support_Arch_A_A","GrandStation_Pillar","Chandelier_TrainStation","HangingLightLong_TrainStation","TrainStationSign"):
    for p,_,c in R:
        if re.search(s+r"(_[A-Z])*_[0-9a-f]{8}$",p): print("YES" if ok(p) else " no",p.split("_Comp_")[-1],"|",c[:105])
for k in json.load(open("palette.json")):
    if re.search("Business_Wall_A_Ar|Transit_Car|Transit_Track|BrickSimple_Arc|Skull|BigClock|Outdoor_Bench|Luggage_B",k["name"]): print("YES" if ok(k["path"]) else " no",k["name"])
