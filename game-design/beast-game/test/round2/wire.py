"""moves spawn pads and labels into the station, makes 4 spawns, removes the old pads. Safe to rerun."""
import json
from ue import *
CD="CreativeDeviceTools.CreativeDeviceSubsystem"
R=lambda a: a["actorPath"] if isinstance(a["actorPath"],dict) else {"refPath":a["actorPath"]}
A={a["label"]:a for a in t(LEVEL,"FindActors",{"filter":{}})[0]}
def move(n,x,y,z,yaw,s=None):
    d={"actor":R(A[n]),"translation":{"x":x,"y":y,"z":z},"rotation":{"pitch":0,"yaw":yaw,"roll":0},"bWorldSpace":True}
    if s: d["scale"]={"x":s,"y":s,"z":s}
    t(ACTOR,"SetActorTransform",d)
for n,y in (("EasyLabel",-1536),("MediumLabel",-560),("HardLabel",464)): move(n,-8990,y,375,-90)
move("StartLabel",-7915,0,330,-90)
dev=[x for x in t(CD,"ListDeviceAssets",{})[0] if "Spawn" in x["displayName"] and "layer" in x["displayName"]]; print([x["displayName"] for x in dev])
for i,(n,x,y) in enumerate((("Player 1 Spawn Pad",-10950,-150),("Player 2 Spawn Pad",-10950,150),("Player 3 Spawn Pad",-11120,-150),("Player 4 Spawn Pad",-11120,150))):
    if n in A: move(n,x,y,100,180)
    elif dev:
        a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":dev[0]["assetPath"]["refPath"],"name":n,"xform":xf(x,y,100,180)}); t(ACTOR,"SetLabel",{"actor":a,"label":n}); print("added",n)
for n in ("EasyPad","MediumPad","HardPad","StartPad"):
    if n in A: t(LEVEL,"RemoveFromScene",{"actor":R(A[n])}); print("removed",n)
A={a["label"]:a for a in t(LEVEL,"FindActors",{"filter":{}})[0]}
for n in A:
    if "Spawn Pad" in n or n=="IslandSettings0":
        try:
            o=t(CD,"ListClassicDeviceOptions",{"devicePath":R(A[n]),"categoryFilter":""})[0]
            print(n,[(x.get("name") or x.get("optionName"),x.get("value") or x.get("currentValue")) for x in (o if isinstance(o,list) else o.get("options",[])) if any(w in json.dumps(x).lower() for w in ("visible","player","start","team"))][:22])
        except Exception as e: print(n,str(e)[:300])
for n in ("EasyLabel","MediumLabel","HardLabel","StartLabel","Player 1 Spawn Pad","Player 2 Spawn Pad","Player 3 Spawn Pad","Player 4 Spawn Pad","train test device"):
    if n in A: t(LEVEL,"SaveActor",{"actor":R(A[n])})
print("saved")
