"""Builds the walk-in station lobby. Safe to rerun: removes every STN_ piece first. Engine XYZ, cm. python station.py"""
import json, time
from ue import *
P={o["name"]:o["path"] for o in json.load(open("palette.json"))}
find=lambda s: next(v for k,v in P.items() if k.startswith(s))
FLOOR,CEIL,WALL,WINARCH,TRIM,ROOF,SUP=map(find,("BP_GrandStation_Floor_A_B","BP_GrandStation_Floor_C_E","BP_GrandStation_Wall_B_A","BP_GrandStation_Wall_B_Window_A","BP_GrandStation_Wall_D_A","BP_GrandStation_Roof_A_A","BP_GrandStation_Support_Arch_A_A"))
ARCH,CAR,TRACK,CHAND,LAMP=map(find,("PPID_CRP_Tilted_Business_Wall_A_Ar","CP_BP_Transit_Car_Passenger_A","BP_Transit_Track_Straight_Dest","BP_LightSource_Chandelier","BP_LightSource_HangingLightLong"))
CHECK="/CRP_Tilted/SetupAssets/Maps/PPIDs/PPID_CRP_Tilted_Business_Floor_A_bf969e71.PPID_CRP_Tilted_Business_Floor_A_bf969e71"
STONE=next(l.split("|")[0] for l in open("rrails.txt",encoding="utf-8") if "BasicTile_f4ffcfeb" in l)
G=512; OX,OY=-11264,-2048          # hall's back-left corner
DEEP,WIDE,PLAT=5,8,2               # hall bays deep, bays wide, platform bays deep
ZF=100                             # walking height: level with the train car floor
n=[0]
def put(kind,path,x,y,z,yaw=0,s=1):
    n[0]+=1
    for k in range(8):                                  # Fortnite packs load on first use: ask, wait, retry
        try: a,_=t(LEVEL,"AddToSceneFromAsset",{"assetPath":path,"name":f"STN_{kind}_{n[0]}","xform":xf(x,y,z,yaw,s)}); break
        except RuntimeError as e:
            if k==7 or "Could not load" not in str(e): raise
            t("EditorToolset.AssetToolset","Exists",{"path":path.split(".")[0]}); time.sleep(1.5)
    t(LEVEL,"SetActorFolder",{"actor":a,"folderPath":"Station/"+kind}); return a
OFF={}
def tile(kind,path,x0,y0,top):                          # lay a floor piece by its real corner, whatever its pivot is
    if path not in OFF:
        a=put(kind,path,x0,y0,top); b=t(ACTOR,"GetActorBounds",{"actor":a})[0]
        OFF[path]=(x0-b["min"]["x"],y0-b["min"]["y"],top-b["max"]["z"]); print("tile",path[-30:],[round(b["max"][c]-b["min"][c]) for c in "xyz"],flush=True)
        t(ACTOR,"SetActorTransform",{"actor":a,"translation":{"x":x0+OFF[path][0],"y":y0+OFF[path][1],"z":top+OFF[path][2]},"bWorldSpace":True})
    else: o=OFF[path]; put(kind,path,x0+o[0],y0+o[1],top+o[2])
def old(): return t(LEVEL,"FindActors",{"filter":{"name":"STN_"}})[0]
def clear(L):
    for a in L: p=a["actorPath"]; t(LEVEL,"RemoveFromScene",{"actor":p if isinstance(p,dict) else {"refPath":p}})
    print("removed",len(L),flush=True)
def build():
    XD=OX+DEEP*G; XP=XD+PLAT*G; H2,H3=ZF+384,ZF+768
    for i in range(DEEP+PLAT):
        for j in range(WIDE): tile("Floor",CHECK if i<DEEP else STONE,OX+G*i,OY+G*j,ZF)
    for i in range(DEEP):                                   # side walls: solid below, arched windows above
        x=OX+G*i+256
        for path,z in ((WALL,ZF),(WINARCH,H2)): put("Walls",path,x,OY,z,0); put("Walls",path,x,-OY,z,180)
    for j in range(WIDE):                                   # back wall, then the door wall
        y=OY+G*j+256
        put("Walls",WALL,OX,y,ZF,-90); put("Walls",WINARCH,OX,y,H2,-90)
        if j==0: put("Doors",ARCH,XD,y,ZF,90,1); put("Walls",WINARCH,XD,y,H2,90)    # small STATION TOUR door (zaiyh 2026-12-18)
        if j==WIDE-1: put("Walls",WALL,XD,y,ZF,90); put("Walls",WINARCH,XD,y,H2,90)
        for x,yaw in ((OX,-90),(XD,90)): put("Walls",WALL,x,y,H3,yaw)      # gables: close front and back up to the ceiling
    for y in (-1024,0,1024): put("Doors",ARCH,XD,y,ZF,90,2)                 # three grand mode doors, side by side
    for i in range(DEEP):                                   # ceiling: curved edges, flat middle
        x=OX+G*i+256; put("Roof",ROOF,x,OY+564,H3,180); put("Roof",ROOF,x,-OY-564,H3,0)
        for j in range(1,WIDE-1): put("Roof",CEIL,x,OY+G*j,H3+384)
    for i in (1,3):
        for y in (-1024,0,1024): put("Lights",CHAND,OX+G*i+256,y,H3+372)
    for i in range(PLAT):                                   # platform ends
        x=XD+G*i+256; put("Walls",WINARCH,x,OY,ZF,0); put("Walls",WINARCH,x,-OY,ZF,180)
    for j in range(WIDE+1): put("Platform",SUP,XD+G+300,OY+G*j,ZF,180)
    for j in (1,3,5,7): put("Lights",LAMP,XD+G,OY+G*j+256,ZF+700)
    xt=XP+240
    for y in (-1060,1050): put("Train",CAR,xt,y,ZF-70,90)
    for k in range(6): put("Train",TRACK,xt,-2050+1025*k,ZF-100)
    enclose()
    print("placed",n[0],flush=True)
def enclose():
    # zaiyh 2026-12-18: he climbed the train and the low platform ends and saw every map. Box the platform in to the hall's
    # roof line: solid brick (no windows) on the far side and both ends, gap fillers at the door wall, and a flat ceiling.
    XD=OX+DEEP*G; XE=XD+4*G; YS=2304; H2,H3=ZF+384,ZF+768
    for z in (ZF,H2,H3):
        for j in range(10): put("Encl",WALL,XE,-YS+G*j+256,z,90)                  # far wall behind the train
        for i in range(4):
            x=XD+G*i+256; put("Encl",WALL,x,-YS,z,0); put("Encl",WALL,x,YS,z,180)  # both ends, full height
        for y in (-YS,YS): put("Encl",WALL,XD,y,z,90)                              # fillers where the ends meet the door wall
    for i in range(4):
        for j in range(-5,6): put("Encl",CEIL,XD+G*i+256,G*j,H3+384)
if __name__=="__main__":
    L=old(); build(); clear(L)   # new first: a piece nothing uses vanishes from UEFN until the project reloads
