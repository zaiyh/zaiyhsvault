import json
from ue import *
CD="CreativeDeviceTools.CreativeDeviceSubsystem"
R=lambda a: a["actorPath"] if isinstance(a["actorPath"],dict) else {"refPath":a["actorPath"]}
A={a["label"]:a for a in t(LEVEL,"FindActors",{"filter":{}})[0]}
def setopt(n,o,v):
    for kw in ({"optionName":o,"value":v},{"optionName":o,"newValue":v},{"name":o,"value":v},{"optionName":o,"optionValue":v}):
        try: r=t(CD,"SetClassicDeviceOption",{"devicePath":R(A[n]),**kw})[0]; print("set",n,o,v,str(r)[:120]); return
        except Exception as e: err=str(e)
    print("ERR",n,o,err[:400])
for i in "1234": setopt(f"Player {i} Spawn Pad","VisibleInGame","False")
o=t(CD,"ListClassicDeviceOptions",{"devicePath":R(A["IslandSettings0"]),"categoryFilter":"","nameFilter":"Player"})[0]
o=o if isinstance(o,list) else o.get("options",[]); print([(x.get("name"),x.get("value")) for x in o][:40])
