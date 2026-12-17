"""the train at all 12 stops, in the station's place and in the tunnel (labels TRS_*). Needs the imported Train meshes. Safe to rerun."""
from ue import *
from stoplib import COLS, ROWS
T="/2c5cb15c-15b3-487f-a6c5-0e3a346f9c6e/Train/"; P=lambda n:f"{T}{n}.{n}"; n=[0]
old=t(LEVEL,"FindActors",{"filter":{"name":"TRS_"}})[0]
def put(m,x,y,z,yaw,folder):
    n[0]+=1; a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":P(m),"name":f"TRS_{folder}_{n[0]}","xform":xf(x,y,z,yaw)}); t(LEVEL,"SetActorFolder",{"actor":a,"folderPath":"Trains/"+folder})
for i,cx in enumerate(COLS):
    for j,cy in enumerate(ROWS):
        f=f"stop{i}{j}"; x=cx-1850                      # travel direction +Y (yaw 90): engine in front, car door in the middle, hopper beside it
        put("SM_Train_Car",x,cy,6,90,f); put("SM_Train_Engine",x,cy+1420,6,90,f); put("SM_Seed_Hopper",cx-1480,cy+330,0,0,f)
        for k in (-1.5,-.5,.5,1.5): put("SM_Train_Track",x,cy+1024*k,6,90,f)
put("SM_Train_Car",6000,0,2,0,"ride"); put("SM_Train_Engine",7420,0,2,0,"ride")
for a in old: p=a["actorPath"]; t(LEVEL,"RemoveFromScene",{"actor":p if isinstance(p,dict) else {"refPath":p}})
print("placed",n[0],"removed",len(old))
