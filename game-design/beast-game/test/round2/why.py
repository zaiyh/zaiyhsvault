import json
from ue import *
P={o["name"]:o["path"] for o in json.load(open("palette.json"))}
def ok(p):
    try: return t("EditorToolset.AssetToolset","Exists",{"path":p.split(".")[0]})[0]
    except Exception as e: return str(e)[:60]
b=[k for k in P if ok(P[k]) is not True]; print("missing before:",len(b),b[:8])
w=next(P[k] for k in P if k.startswith("BP_GrandStation_Wall_B_A"))
for q in ("BP GrandStation Wall B A","grand station wall"):
    r,_=t("SemanticSearchToolset.SemanticSearchToolset","Search",{"query":q,"classFilter":[],"pathRegexes":[],"k":40})
    print(q,"| in results:",any(x["path"]["refPath"]==w for x in r),"| exists now:",ok(w))
b=[k for k in P if ok(P[k]) is not True]; print("missing after:",len(b),b[:8])
alt=[l.split("|")[0] for l in open("rrails.txt",encoding="utf-8") if "GrandStation_Wall_B_A_" in l or "GrandStation_Wall_C_A_" in l]; print([(a[-16:],ok(a)) for a in alt])
