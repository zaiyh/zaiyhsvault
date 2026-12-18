"""the train at all 12 stops, in the station's place and in the tunnel (labels TRS_*). Needs the imported Train meshes. Safe to rerun."""
from ue import *
import re
# zaiyh 2026-12-18: "behind the station there's no train": the trains were still at the old (pre-3x) stop grid.
# One train per real stop, from the Verse stop list (UE y = -Left).
STOPS=[(float(a),-float(b)) for a,b in re.findall(r"Centre := \(([-0-9.]+), ([-0-9.]+)\)",open("../../Content/bt_stops.verse",encoding="utf-8").read())]
T="/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Train/"; P=lambda n:f"{T}{n}.{n}"; n=[0]
old=t(LEVEL,"FindActors",{"filter":{"name":"TRS_"}})[0]
def put(m,x,y,z,yaw,folder):
    n[0]+=1; a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":P(m),"name":f"TRS_{folder}_{n[0]}","xform":xf(x,y,z,yaw)}); t(LEVEL,"SetActorFolder",{"actor":a,"folderPath":"Trains/"+folder})
for i,(cx,cy) in enumerate(STOPS):
    if True:
        f=f"stop{i:02d}"; x=cx-1850                      # travel direction +Y (yaw 90): engine in front, car door in the middle, hopper beside it
        put("SM_Train_Car",x,cy,6,90,f); put("SM_Train_Engine",x,cy+1420,6,90,f); put("SM_Seed_Hopper",cx-1480,cy+330,0,0,f)
        for k in (-1.5,-.5,.5,1.5): put("SM_Train_Track",x,cy+1024*k,6,90,f)
put("SM_Train_Car",-40000,0,2,0,"ride"); put("SM_Train_Engine",-38580,0,2,0,"ride")     # RideAt moved -46000 (2026-12-18)
for a in old: p=a["actorPath"]; t(LEVEL,"RemoveFromScene",{"actor":p if isinstance(p,dict) else {"refPath":p}})
print("placed",n[0],"removed",len(old))
